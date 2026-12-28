import sys, json, collections, bisect
from datetime import datetime, timedelta, timezone
sys.path.insert(0, '/tmp/claude-0/s/708334061734/scratchpad/day28d')
from klv_eval import eval_filter, run_flow
W = '/tmp/claude-0/s/708334061734/scratchpad/wb3qa/'
import os; os.chdir(W)
exec(open(W + 'sim.py').read())          # P, cat, truth (product-type truth)
BK = json.load(open('/home/user/Noodlez/docs/klaviyo-backups/2026-12-28/V8dQMa_current.json'))
DEF = BK['get_flow']['result']['data']['attributes']['definition']
ACT = {a['id']: a for a in DEF['actions']}
S1, S2 = ACT['130265042'], ACT['130265044']
NAME = {'130265043': 'BRAS', '130265045': 'SHAPEWEAR', '130265046': 'MIXED'}
PO_M, OP_M = DEF['triggers'][0]['id'], S1['data']['profile_filter']['condition_groups'][0]['conditions'][0]['metric_id']

po = json.load(open('joined2.json'))['po']
op = json.load(open('joined.json'))['op']
T = lambda s: datetime.fromisoformat(s)
ev = collections.defaultdict(list)
for r in po:
    r['t'] = T(r['dt'])
    ev[r['pid']].append(dict(metric=PO_M, t=r['t'], props={'$value': r['value']}, ref=r))
for o in op:
    ev[o['pid']].append(dict(metric=OP_M, t=T(o['dt']), props={'ProductID': o['prod'], 'Collections': o['coll']}, prod=o['prod']))
for v in ev.values(): v.sort(key=lambda e: e['t'])
END = max(e['t'] for v in ev.values() for e in v)

def split_route(prof, now):
    """Walk split1 -> split2 exactly as linked; return email action id + path."""
    cur = '130265042'; path = []
    while cur in ('130265042', '130265044'):
        a = ACT[cur]; ok = eval_filter(a['data']['profile_filter'], prof, now)
        path.append((cur, ok)); cur = a['links']['next_if_true' if ok else 'next_if_false']
    return cur, path

def tclass(evs):
    return truth([dict(prod=e['prod']) for e in evs]) if evs else 'NO_LINES'

L = ['BRAS', 'SHAPEWEAR', 'MIXED']
rows = []
for r in po:
    if r['value'] <= 5: continue
    send = r['t'] + timedelta(days=60)
    allev = ev[r['pid']]
    prof = dict(events=allev, segments=set(), email_consent=True)
    act, path = split_route(prof, send)
    k = NAME[act]
    win = [e for e in allev if e['metric'] == OP_M and send - timedelta(days=61) <= e['t'] <= send]
    rows.append(dict(name=r['name'], t=r['t'], value=r['value'], k=k, path=path,
                     t_trig=tclass([dict(prod=l['prod']) for l in r['lines']]) if r['lines'] else 'NO_LINES',
                     t_win=tclass(win),
                     full=send <= END, lines=r['lines'], win=win, pid=r['pid']))

def report(rs, key, label):
    cm = collections.Counter((x[key], x['k']) for x in rs)
    n = len(rs); acc = sum(v for (a, b), v in cm.items() if a == b)
    print('%-28s N=%5d correct=%5d acc=%.2f%%' % (label, n, acc, 100 * acc / n if n else 0))
    return cm

out = {}
for key in ('t_win', 't_trig'):
    print('\n=== truth basis:', key)
    for lab, f in [('all >£5 orders w/ lines', lambda x: x['t_trig'] != 'NO_LINES'),
                   ('  since 1 Oct', lambda x: x['t_trig'] != 'NO_LINES' and x['t'] >= T('2026-10-01T00:00:00+00:00')),
                   ('  since 1 Nov', lambda x: x['t_trig'] != 'NO_LINES' and x['t'] >= T('2026-11-01T00:00:00+00:00')),
                   ('  window fully observed', lambda x: x['t_trig'] != 'NO_LINES' and x['full'])]:
        cm = report([x for x in rows if f(x)], key, lab)
        if lab.startswith('all'):
            print('   confusion truth(rows) x saved-split(cols)', L)
            for t in L: print('   %-10s' % t, [cm[(t, k)] for k in L])
            out[key] = {f'{t}->{k}': cm[(t, k)] for t in L for k in L}
nol = [x for x in rows if x['t_trig'] == 'NO_LINES']
print('\norders >£5 with no Ordered Product events:', len(nol), collections.Counter(x['k'] for x in nol))

# mismatch types (window truth)
print('\n=== mismatches vs window truth')
mm = collections.defaultdict(list)
for x in rows:
    if x['t_trig'] != 'NO_LINES' and x['t_win'] != x['k']: mm[(x['t_win'], x['k'])].append(x)
for key, rs in sorted(mm.items(), key=lambda kv: -len(kv[1])):
    why = collections.Counter()
    for x in rs:
        for e in x['win']:
            p = P.get(e['prod']) or P.get(str(e['prod']))
            why[(e['prod'], p and p['t'], tuple(e['props']['Collections']))] += 1
    print(key, len(rs), 'eg', [x['name'] for x in rs[:5]])
    for w, n in why.most_common(5): print('     ', n, w)
print('\n=== mismatches vs trigger-order truth')
mm2 = collections.defaultdict(list)
for x in rows:
    if x['t_trig'] != 'NO_LINES' and x['t_trig'] != x['k']: mm2[(x['t_trig'], x['k'])].append(x)
for key, rs in sorted(mm2.items(), key=lambda kv: -len(kv[1])):
    cause = collections.Counter('other orders in 61d window' if x['t_win'] == x['k'] else 'rule vs product-type' for x in rs)
    print(key, len(rs), dict(cause), 'eg', [x['name'] for x in rs[:5]])

print('\n=== camisole orders')
for x in rows:
    if x['name'] in ('#SS132211', '#SS147251'):
        print(x['name'], 'saved split ->', x['k'], 'path', x['path'], 'truth_trig', x['t_trig'], 'truth_win', x['t_win'])

# mutual exclusivity: every journey reaches exactly one email (no flow filter)
cnt = collections.Counter()
for x in rows[:]:
    r = next(e for e in ev[x['pid']] if e['metric'] == PO_M and e['ref']['name'] == x['name'])
    res = run_flow(DEF, dict(events=ev[x['pid']], segments=set(), email_consent=True), r, check_flow_filter=False)
    cnt[len(res['sends'])] += 1
print('\nexclusivity: journeys by number of emails reached (flow filters off):', dict(cnt))
# structural: enumerate all paths from entry
def paths(a, acc):
    A = ACT[a]
    if A['type'] == 'send-email':
        return [acc + [a]] if A['links']['next'] is None else paths(A['links']['next'], acc + [a])
    if A['type'] == 'conditional-split':
        return paths(A['links']['next_if_true'], acc + [a]) + paths(A['links']['next_if_false'], acc + [a])
    return paths(A['links']['next'], acc + [a])
ps = paths(DEF['entry_action_id'], [])
print('structural paths:', len(ps), [[p for p in q if ACT[p]['type'] == 'send-email'] for q in ps])
json.dump(dict(confusion=out, n=len(rows)), open('/tmp/claude-0/s/708334061734/scratchpad/day28d/branch_acc.json', 'w'))
import pickle; pickle.dump([{k: v for k, v in x.items() if k not in ('win', 'lines')} for x in rows], open('/tmp/claude-0/s/708334061734/scratchpad/day28d/rows.pkl', 'wb'))

print('\n=== mismatch (window truth) by month & cause')
bym = collections.Counter()
for x in rows:
    if x['t_trig'] == 'NO_LINES' or x['t_win'] == x['k']: continue
    empty = any(not e['props']['Collections'] for e in x['win'])
    bym[(x['t'].strftime('%Y-%m'), 'empty Collections on event' if empty else 'other')] += 1
for k in sorted(bym): print(k, bym[k])
print('\n=== since 1 Nov mismatches detail')
for x in rows:
    if x['t_trig'] == 'NO_LINES' or x['t_win'] == x['k'] or x['t'] < T('2026-11-01T00:00:00+00:00'): continue
    print(x['name'], x['t_win'], '->', x['k'], [(e['prod'], (P.get(e['prod']) or {}).get('t'), e['props']['Collections']) for e in x['win']])
# OP events with empty Collections by month
em = collections.Counter(); tot = collections.Counter()
for o in op:
    m = o['dt'][:7]; tot[m] += 1; em[m] += (not o['coll'])
print('\nOP events with empty Collections by month:', {m: f'{em[m]}/{tot[m]}' for m in sorted(tot)})
