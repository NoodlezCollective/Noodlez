"""Generic evaluator for SAVED Klaviyo flow profile_filter / trigger_filter JSON.

Semantics (Klaviyo flows API):
  * profile_filter.condition_groups -> ANDed
  * conditions inside one group      -> ORed
  * profile-metric condition: count of the profile's events of metric_id that
    (a) fall inside timeframe_filter and (b) satisfy ALL metric_filters (AND,
    per event), compared with measurement_filter.
  * trigger_filter (metric-property conditions) evaluated against the trigger
    event's properties, same group/condition semantics.

A "profile" is a dict:
  {'events': [{'metric': 'XteH8d', 't': datetime, 'props': {...}}, ...],
   'segments': set(group ids), 'email_consent': bool}
Evaluation context: now (datetime of the check), flow_start (datetime the
profile entered the flow = trigger event time).

The evaluator raises on any condition / operator type it does not know, so an
unsupported saved rule can never be silently treated as true/false.
"""
from datetime import datetime, timedelta, timezone

UNIT = {'day': timedelta(days=1), 'days': timedelta(days=1),
        'week': timedelta(weeks=1), 'weeks': timedelta(weeks=1),
        'hour': timedelta(hours=1), 'hours': timedelta(hours=1)}


class Unsupported(Exception):
    pass


def _dt(x):
    if isinstance(x, datetime):
        return x
    d = datetime.fromisoformat(str(x).replace('Z', '+00:00'))
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def num_cmp(op, a, b):
    if a is None:
        # missing property: only "not-equals" can be satisfied (Klaviyo treats
        # missing as not equal); every ordering comparison is false.
        return op == 'not-equals'
    a = float(a); b = float(b)
    return {'equals': a == b, 'not-equals': a != b,
            'greater-than': a > b, 'greater-than-or-equal': a >= b,
            'less-than': a < b, 'less-than-or-equal': a <= b}[op] if op in (
        'equals', 'not-equals', 'greater-than', 'greater-than-or-equal',
        'less-than', 'less-than-or-equal') else _raise(op)


def _raise(op):
    raise Unsupported(op)


def list_cmp(op, vals, wanted):
    vals = set(vals or [])
    wanted = set(wanted)
    if op == 'contains-any':
        return bool(vals & wanted)
    if op == 'not-contains-any':
        return not (vals & wanted)
    if op == 'contains-all':
        return wanted <= vals
    if op == 'not-contains-all':
        return not (wanted <= vals)
    if op == 'contains':
        return bool(vals & wanted)
    if op == 'not-contains':
        return not (vals & wanted)
    raise Unsupported(op)


def str_cmp(op, a, b):
    a = '' if a is None else str(a)
    if op == 'equals': return a == b
    if op == 'not-equals': return a != b
    if op == 'contains': return b in a
    if op == 'not-contains': return b not in a
    if op == 'starts-with': return a.startswith(b)
    if op == 'ends-with': return a.endswith(b)
    if op == 'any': return isinstance(b, list) and a in b
    raise Unsupported(op)


def value_filter(f, v):
    t = f['type']; op = f['operator']
    if t == 'numeric':
        return num_cmp(op, v, f['value'])
    if t == 'list':
        return list_cmp(op, v, f['value'])
    if t == 'string':
        return str_cmp(op, v, f['value'])
    if t == 'boolean':
        return (bool(v) == bool(f['value'])) if op == 'equals' else _raise(op)
    raise Unsupported(t)


def in_timeframe(tf, t, now, flow_start):
    if tf is None:
        return t <= now                      # "over all time"
    op = tf['operator']
    if op == 'in-the-last':
        return now - tf['quantity'] * UNIT[tf['unit']] <= t <= now
    if op == 'flow-start':
        # "since starting this flow": events strictly after flow entry
        return flow_start < t <= now
    if op == 'after':
        return _dt(tf.get('date') or tf.get('value')) < t <= now
    if op == 'before':
        return t < _dt(tf.get('date') or tf.get('value')) and t <= now
    if op == 'between-static':
        return _dt(tf['start']) <= t <= _dt(tf['end']) and t <= now
    raise Unsupported('timeframe ' + op)


def eval_condition(c, prof, now, flow_start, trigger_props=None):
    typ = c['type']
    if typ == 'profile-metric':
        if c.get('measurement', 'count') != 'count':
            raise Unsupported('measurement ' + c.get('measurement'))
        n = 0
        for e in prof['events']:
            if e['metric'] != c['metric_id']:
                continue
            if not in_timeframe(c.get('timeframe_filter'), e['t'], now, flow_start):
                continue
            if all(value_filter(mf['filter'], e['props'].get(mf['property']))
                   for mf in (c.get('metric_filters') or [])):
                n += 1
        return num_cmp(c['measurement_filter']['operator'], n, c['measurement_filter']['value'])
    if typ == 'profile-group-membership':
        mem = bool(set(c['group_ids']) & set(prof.get('segments', ())))
        return mem if c['is_member'] else not mem
    if typ == 'profile-marketing-consent':
        cons = c['consent']
        if cons['channel'] != 'email':
            raise Unsupported('consent channel')
        ok = bool(prof.get('email_consent'))
        return ok if cons['can_receive_marketing'] else not ok
    if typ == 'metric-property':
        return value_filter(c['filter'], (trigger_props or {}).get(c['field']))
    raise Unsupported('condition ' + typ)


def eval_filter(flt, prof, now, flow_start=None, trigger_props=None, trace=None):
    """groups AND; conditions within a group OR. Empty/None filter = True."""
    if not flt or not flt.get('condition_groups'):
        return True
    res = True
    for gi, g in enumerate(flt['condition_groups']):
        gr = any(eval_condition(c, prof, now, flow_start, trigger_props) for c in g['conditions'])
        if trace is not None:
            trace.append((gi, gr))
        res = res and gr
    return res


def run_flow(defn, prof, trigger_event, check_flow_filter=True):
    """Walk a saved flow definition for one trigger event.
    Returns dict(entered, sends=[(action_id, message name, send time)], exit_reason).
    Flow profile_filter is checked at entry, after every delay and before every
    send (Klaviyo re-evaluates flow filters as the profile moves; failing = exit).
    A message's additional_filters failing = that email is skipped, the profile
    continues down the flow."""
    t0 = trigger_event['t']
    trig = defn['triggers'][0]
    if trig.get('id') != trigger_event['metric']:
        return dict(entered=False, sends=[], exit_reason='other metric')
    if not eval_filter(trig.get('trigger_filter'), prof, t0, t0, trigger_event['props']):
        return dict(entered=False, sends=[], exit_reason='trigger filter')
    pf = defn.get('profile_filter')
    if check_flow_filter and not eval_filter(pf, prof, t0, t0):
        return dict(entered=False, sends=[], exit_reason='flow filter at entry')
    acts = {a['id']: a for a in defn['actions']}
    cur = defn['entry_action_id']; now = t0; sends = []; path = []; skipped = []
    while cur:
        a = acts[cur]; path.append(cur)
        if a['type'] == 'time-delay':
            now = now + a['data']['value'] * UNIT[a['data']['unit']]
            if check_flow_filter and not eval_filter(pf, prof, now, t0):
                return dict(entered=True, sends=sends, skipped=skipped, exit_reason='flow filter at ' + cur, path=path)
            cur = a['links']['next']
        elif a['type'] == 'conditional-split':
            ok = eval_filter(a['data']['profile_filter'], prof, now, t0)
            cur = a['links']['next_if_true' if ok else 'next_if_false']
        elif a['type'] == 'send-email':
            if check_flow_filter and not eval_filter(pf, prof, now, t0):
                return dict(entered=True, sends=sends, skipped=skipped, exit_reason='flow filter at ' + cur, path=path)
            af = a['data']['message'].get('additional_filters')
            if eval_filter(af, prof, now, t0):
                sends.append((cur, a['data']['message']['name'], now))
            else:
                skipped.append((cur, a['data']['message']['name'], now))
            cur = a['links']['next']
        else:
            raise Unsupported('action ' + a['type'])
    return dict(entered=True, sends=sends, skipped=skipped, exit_reason=None, path=path)
