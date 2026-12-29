"""Extended XS1 additional_filters evaluator (29 Dec 2026). Adds the `sum` measurement.

Usage: python3 evalfilt2.py <filters.json> [--label NAME] [--window-shift-days N]
  filters.json: raw additional_filters object or a get_flow_action response.

Semantics modelled (as Klaviyo is understood to evaluate message additional filters at send time):
  * groups are ANDed, conditions inside a group are ORed
  * send time S = delivery + 14 days; "in-the-last N days" window = [S - N days, S]
  * count  = number of Placed Order events in the window that match every metric_filter
  * sum    = sum of $value over the same matching events (0 when there are none)
  * metric_filters on $value are treated as NEVER matching (segment evidence, 28 Dec),
    unless --value-filters-work is given
  * live flow filter "Placed Order zero times since flow start" (any value) is applied first;
    30-day re-entry is applied on the trigger
Inputs are session-scratchpad datasets (personal data; not committed). This script prints
aggregates and anonymised case descriptions only (no ids, names, emails or codes).
"""
import json, glob, collections, sys
from datetime import datetime, timedelta
P = datetime.fromisoformat; C = collections.Counter; D = timedelta(days=1)
S = '/tmp/claude-0/s/708334061734/scratchpad/'
args = sys.argv[1:]
VALUE_FILTERS_WORK = '--value-filters-work' in args
SHIFT = 0
if '--window-shift-days' in args: SHIFT = float(args[args.index('--window-shift-days') + 1])
LABEL = args[args.index('--label') + 1] if '--label' in args else args[0]

def find_af(o):
    if isinstance(o, dict):
        if 'additional_filters' in o: return o['additional_filters']
        if 'condition_groups' in o: return o
        for v in o.values():
            r = find_af(v)
            if r is not None: return r
    return None
AF = find_af(json.load(open(args[0])))
MEM = {'SJPazY': set(json.load(open(S + 'day28d/sjpazy_members.json')))}

# ---- Placed Order data: 7,888 events to 28 Dec 00:07 (classified) + 27 events to 28 Dec 22:38 ----
R = {r['name']: r for r in json.load(open(S + 'exch/rows2.json'))}
def ufc(r): return any(d['type'] == 'discount_code' and d['value_type'] == 'fixed_amount' for d in r['da']) and any(not s.startswith('SHARED') for s in r['shapes'])
for r in R.values():
    r['ex0'] = r['sub'] == 0; r['ex1'] = (not r['ex0']) and ufc(r) and (r['pct'] or 0) >= 0.5
po = json.load(open(S + 'wb3qa/joined2.json'))['po']
for o in po:
    o['t'] = P(o['dt']); r = R.get(o['name'])
    o['cls'] = 'ex0' if r and r['ex0'] else ('topup' if r and r['ex1'] else 'gen')
    o['props'] = {'$value': o['value'] or 0, 'Total Discounts': (float(r['tdisc']) if r and r['tdisc'] is not None else None)}
seen = {o['id'] for o in po}
for n in json.load(open(S + 'd29x/po_new.json')):
    if n['id'] in seen: continue
    po.append(dict(id=n['id'], t=P(n['dt']), pid=n['pid'], oid=n['oid'], value=n['value'],
                   cls='ex0' if n['sub'] == 0 else 'gen',  # new orders: subtotal 0 = exchange; none look like top-ups
                   props={'$value': n['value'], 'Total Discounts': n['td']}))
POMAX = max(o['t'] for o in po)
byp = collections.defaultdict(list)
for o in po: byp[o['pid']].append(o)
oidmap = {o['oid']: o for o in po if o['oid']}

OPS = {'equals': lambda a, b: a == b, 'not-equals': lambda a, b: a != b, 'greater-than': lambda a, b: a > b,
       'greater-than-or-equal': lambda a, b: a >= b, 'less-than': lambda a, b: a < b, 'less-than-or-equal': lambda a, b: a <= b}
def mf_ok(o, mfs):
    for m in mfs or []:
        f = m['filter']
        if m['property'] in ('$value', 'value', 'Value') and not VALUE_FILTERS_WORK: return False
        v = o['props'].get(m['property'])
        if v is None: return False
        if f['type'] != 'numeric': raise SystemExit('unsupported filter ' + json.dumps(f))
        if not OPS[f['operator']](float(v), f['value']): return False
    return True
def cond_ok(c, pid, at, flow_start):
    if c['type'] == 'profile-group-membership':
        return (any(pid in MEM.get(g, set()) for g in c['group_ids']) == c['is_member']), []
    if c['type'] == 'profile-metric':
        assert c['metric_id'] == 'XteH8d' and c['measurement'] in ('count', 'sum')
        tf = c['timeframe_filter']
        if tf['operator'] == 'in-the-last':
            assert tf['unit'] == 'day'; lo = at - (tf['quantity'] + SHIFT) * D
        elif tf['operator'] == 'flow-start': lo = flow_start
        else: raise SystemExit('tf ' + json.dumps(tf))
        hits = [o for o in byp[pid] if lo <= o['t'] <= at and (tf['operator'] != 'flow-start' or o['t'] > lo) and mf_ok(o, c.get('metric_filters'))]
        meas = len(hits) if c['measurement'] == 'count' else round(sum(o['props']['$value'] for o in hits), 2)
        return OPS[c['measurement_filter']['operator']](meas, c['measurement_filter']['value']), hits
    raise SystemExit('unsupported cond ' + c['type'])
def groups_eval(af, pid, at, fs):
    fails = []
    for gi, g in enumerate((af or {}).get('condition_groups', [])):
        okg = False; hs = []
        for c in g['conditions']:
            ok, h = cond_ok(c, pid, at, fs)
            okg = okg or ok; hs += h
        if not okg: fails.append((gi, hs))
    return not fails, fails
FLOW_FILTER = {'condition_groups': [{'conditions': [{'type': 'profile-metric', 'metric_id': 'XteH8d', 'measurement': 'count', 'measurement_filter': {'type': 'numeric', 'operator': 'equals', 'value': 0}, 'timeframe_filter': {'type': 'date', 'operator': 'flow-start'}, 'metric_filters': None}]}]}

# ---- Delivered Shipment data: 7,000 events (31 Jul - 24 Dec) + 154 events fetched 29 Dec (24-29 Dec) ----
ev = []; ids = set()
for f in sorted(glob.glob(S + 'day28/dsx/e*.json')) + [S + 'd29x/ds_raw1.json'] + sorted(glob.glob(S + 'd29x/ds_raw[2-9].json')):
    for e in json.load(open(f))['result']['data']:
        if e['id'] in ids: continue
        ids.add(e['id']); a = e['attributes']; p = a['event_properties']
        ev.append(dict(id=e['id'], T=P(a['datetime']), pid=e['relationships']['profile']['data']['id'], oid=str(p.get('$event_id', '')).split(':')[0]))
ev.sort(key=lambda x: x['T'])
for x in ev:
    x['S'] = x['T'] + 14 * D; o = oidmap.get(x['oid']); x['cls'] = o['cls'] if o else 'unk'

def run(af, start=None, end=None):
    last = {}; out = []
    for x in ev:
        if start and x['T'] < start: continue
        if end and x['T'] >= end: continue
        if x['pid'] in last and x['T'] - last[x['pid']] < 30 * D: continue
        last[x['pid']] = x['T']
        if not groups_eval(FLOW_FILTER, x['pid'], x['S'], x['T'])[0]: continue
        ok, fails = groups_eval(af, x['pid'], x['S'], x['T'])
        out.append((x, ok, fails))
    return out
def classify(x, fails):
    trig = [o for _, hs in fails for o in hs]
    gz = [g for g, _ in fails]
    if x['cls'] in ('ex0', 'topup'): return 'exchange/top-up delivery'
    if trig and any(o['cls'] != 'gen' for o in trig): return 'genuine delivery, same customer had an exchange/top-up order in window'
    if not trig and fails and all(any(c['type'] == 'profile-group-membership' for c in AF['condition_groups'][g]['conditions']) for g in gz): return 'hold list SJPazY'
    if x['cls'] == 'unk': return 'delivery order not in local data'
    return 'WRONGFUL: genuine, triggered only by genuine orders'
def desc(x, fails):
    trig = sorted({id(o): o for _, hs in fails for o in hs}.values(), key=lambda o: o['t'])
    return '%s delivery (%s): window orders [%s]' % (x['T'].strftime('%Y-%m-%d'), x['cls'], ', '.join(
        '%s %+.0fd value %.2f TD %s' % (o['cls'], (o['t'] - x['T']).total_seconds() / 86400, o['props']['$value'], o['props']['Total Discounts']) for o in trig))

if __name__ == '__main__':
    print('==', LABEL, '| $value metric filters', 'WORK' if VALUE_FILTERS_WORK else 'never match', '| window shift', SHIFT)
    print('deliveries', len(ev), ev[0]['T'].date(), '->', ev[-1]['T'].date(), '| orders', len(po), 'to', POMAX)
    hist_end = P('2026-12-16T00:00:00+00:00')
    for lab, st, en in (('HISTORY (deliveries 31 Jul - 15 Dec, steady state, 30-day re-entry)', None, hist_end),
                        ('HISTORY incl. 16-24 Dec (same population as the earlier 6,367 run)', None, P('2026-12-24T21:45:07+00:00'))):
        res = run(AF, st, en); rem = [r for r in res if not r[1]]
        print(lab); print('  baseline XS1 sends', len(res), '| removed', len(rem))
        cc = C(classify(x, f) for x, ok, f in rem)
        for k, v in sorted(cc.items()): print('   ', v, k)
        for x, ok, f in rem:
            k = classify(x, f)
            if k.startswith('genuine') or k.startswith('WRONG') or k.startswith('delivery order'): print('     case:', k, '|', desc(x, f))
        miss = [x for x, ok, f in res if ok and x['cls'] in ('ex0', 'topup')]
        exd = [x for x, ok, f in res if x['cls'] in ('ex0', 'topup')]
        print('  exchange/top-up deliveries reaching XS1 send:', len(exd), '| removed', len(exd) - len(miss), '| missed (still sent)', len(miss), C(x['cls'] for x in miss))
        for x in miss:
            ok, f = groups_eval(AF, x['pid'], x['S'], x['T'])
            # describe what the rule saw
            hs = [o for o in byp[x['pid']] if x['S'] - 45 * D <= o['t'] <= x['S']]
            print('     miss:', x['T'].strftime('%Y-%m-%d'), x['cls'], '| 45d window orders:', [(o['cls'], round((o['t'] - x['T']).total_seconds() / 86400), o['props']['$value'], o['props']['Total Discounts']) for o in sorted(hs, key=lambda o: o['t'])])
    res = run(AF, None, hist_end)
    m = collections.defaultdict(C)
    for x, ok, f in res:
        mo = x['T'].strftime('%Y-%m'); m[mo]['sends'] += 1
        if not ok: m[mo]['removed:' + classify(x, f)[:24]] += 1
    print('MONTHLY (by delivery month, history to 15 Dec):')
    for mo in sorted(m): print('  ', mo, dict(m[mo]))
    # ---- v4 pending: entries since go-live 16 Dec (no earlier v4 entries -> re-entry starts fresh) ----
    s = P('2026-12-16T00:00:00+00:00'); allv = [x for x in ev if x['T'] >= s]
    r1 = run(AF, start=s)
    print('V4 PENDING: deliveries since 16 Dec', len(allv), C(x['T'].strftime('%m-%d') for x in allv))
    print('  entries after 30-day re-entry and passing live flow filter (orders to', POMAX, '):', len(r1))
    rem = [r for r in r1 if not r[1]]
    print('  removed by additional_filters', len(rem), C(classify(x, f) for x, ok, f in rem), '| by delivery class', C(x['cls'] for x, ok, f in rem))
    for x, ok, f in rem:
        k = classify(x, f)
        if not k.startswith('exchange'): print('     case:', k, '|', desc(x, f))
    print('  exchange/top-up entries still sent:', sum(1 for x, ok, f in r1 if ok and x['cls'] in ('ex0', 'topup')))
    print('  send dates of removed:', sorted(C(x['S'].strftime('%m-%d') for x, ok, f in rem).items()))
