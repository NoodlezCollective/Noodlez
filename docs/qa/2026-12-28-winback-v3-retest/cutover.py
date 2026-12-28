import sys, json, collections, copy
from datetime import datetime, timedelta, timezone
sys.path.insert(0, '/tmp/claude-0/s/708334061734/scratchpad/day28d')
from klv_eval import eval_filter, run_flow
W = '/tmp/claude-0/s/708334061734/scratchpad/wb3qa/'; DD = '/tmp/claude-0/s/708334061734/scratchpad/day28d/'
D = timedelta(days=1); S1 = timedelta(seconds=1); U = timezone.utc
TT = lambda s: datetime.fromisoformat(s)
V3 = json.load(open('/home/user/Noodlez/docs/klaviyo-backups/2026-12-28/V8dQMa_current.json'))['get_flow']['result']['data']['attributes']['definition']
V2 = json.load(open(DD + 'raw_v2.json'))['result']['data']['attributes']['definition']
PO_M = 'XteH8d'; OP_M = 'VENPBJ'

def v2_group(T):  # proposed: Placed Order (any value) zero times after T
    return {"conditions": [{"type": "profile-metric", "metric_id": PO_M, "measurement": "count",
            "measurement_filter": {"type": "numeric", "operator": "equals", "value": 0},
            "timeframe_filter": {"type": "date", "operator": "after", "date": T.isoformat()},
            "metric_filters": None}]}
def v3_group(T):  # proposed: Placed Order where $value > 5 at least once after T
    return {"conditions": [{"type": "profile-metric", "metric_id": PO_M, "measurement": "count",
            "measurement_filter": {"type": "numeric", "operator": "greater-than-or-equal", "value": 1},
            "timeframe_filter": {"type": "date", "operator": "after", "date": T.isoformat()},
            "metric_filters": [{"property": "$value", "filter": {"type": "numeric", "operator": "greater-than", "value": 5}}]}]}
def v2_group_alt(T):  # alternative: >£5 orders only
    g = v2_group(T); g['conditions'][0]['metric_filters'] = [{"property": "$value", "filter": {"type": "numeric", "operator": "greater-than", "value": 5}}]
    return g
def with_group(defn, g):
    d = copy.deepcopy(defn); d['profile_filter']['condition_groups'].append(g); return d

REAL_T = datetime(2026, 12, 29, 3, tzinfo=U)
json.dump(dict(T=REAL_T.isoformat(), v2_new_group=v2_group(REAL_T), v3_new_group=v3_group(REAL_T),
               v2_alternative_group=v2_group_alt(REAL_T),
               v2_profile_filter_after=with_group(V2, v2_group(REAL_T))['profile_filter'],
               v3_profile_filter_after=with_group(V3, v3_group(REAL_T))['profile_filter']),
          open(DD + 'cutover_rules_proposed.json', 'w'), indent=1, ensure_ascii=False)

def simulate(events_by_pid, T, v2_g=v2_group, v3_from=None, pids=None, trig_from=None):
    """Return per-profile send lists for baseline (v2 live, v3 off) and cutover."""
    v2c = with_group(V2, v2_g(T)); v3c = with_group(V3, v3_group(T))
    v3_from = v3_from or (T - 2 * D)          # v3 switched on shortly before T
    out = {}
    for pid in (pids or events_by_pid):
        evs = events_by_pid[pid]
        prof = dict(events=evs, segments=set(), email_consent=True)
        base, cut = [], []
        for e in evs:
            if e['metric'] != PO_M or (trig_from and e['t'] < trig_from): continue
            for s in run_flow(V2, prof, e)['sends']: base.append(('v2', s[1][:3], s[2], e['t']))
            for s in run_flow(v2c, prof, e)['sends']: cut.append(('v2', s[1][:3], s[2], e['t']))
            if e['t'] >= v3_from:
                for s in run_flow(v3c, prof, e)['sends']: cut.append(('v3', s[1][:6], s[2], e['t']))
        out[pid] = (sorted(base, key=lambda x: x[2]), sorted(cut, key=lambda x: x[2]))
    return out

def checks(sends, horizon=None):
    """overlap: v2 WB1 and a v3 email within 60 days of each other; also >1 day-60 email within 60d."""
    c = sends
    if horizon: c = [s for s in c if s[2] <= horizon]
    wb1 = [s for s in c if s[0] == 'v2' and s[1] == 'WB1']; v3 = [s for s in c if s[0] == 'v3']
    ov = sum(1 for a in wb1 for b in v3 if abs(a[2] - b[2]) < 60 * D)
    d60 = sorted(wb1 + v3, key=lambda s: s[2])
    dup = sum(1 for i in range(1, len(d60)) if d60[i][2] - d60[i - 1][2] < 60 * D)
    return ov, dup

# ---------------- synthetic cases at the real T -----------------
def mk(orders):
    evs = []
    for t, v, coll in orders:
        evs.append(dict(metric=PO_M, t=t, props={'$value': v}))
        evs.append(dict(metric=OP_M, t=t + S1, props={'ProductID': 1, 'Collections': coll}))
    return sorted(evs, key=lambda e: e['t'])
B = ['Bras']; SW = ['Shorts']
T = REAL_T
SYN = {
 'pre-T only (order T-30d)': [(T - 30 * D, 40, B)],
 'pre-T only, WB2 after T (order T-75d)': [(T - 75 * D, 40, B)],
 'post-T only >£5 (T+5d)': [(T + 5 * D, 40, SW)],
 'pre-T then post-T >£5 (T-30d, T+10d)': [(T - 30 * D, 40, B), (T + 10 * D, 35, SW)],
 'pre-T then post-T <=£5 exchange (T-30d, T+10d £3.99)': [(T - 30 * D, 40, B), (T + 10 * D, 3.99, B)],
 'pre-T then post-T top-up exchange >£5 (£9)': [(T - 30 * D, 40, B), (T + 10 * D, 9.0, B)],
 'post-T <=£5 only (T+5d £3.99)': [(T + 5 * D, 3.99, B)],
 'order exactly at T': [(T, 40, B)],
 'order at T-1s': [(T - S1, 40, B)],
 'order at T+1s': [(T + S1, 40, B)],
 'pre-T exchange £5.00 exactly then nothing': [(T - 20 * D, 40, B), (T - 10 * D, 5.0, B)],
 'post-T >£5 then post-T <=£5 exchange': [(T + 5 * D, 40, B), (T + 20 * D, 3.99, B)],
 'post-T >£5 then post-T >£5 repeat': [(T + 5 * D, 40, B), (T + 30 * D, 40, SW)],
}
print('=== synthetic cases, T =', T.isoformat())
syn_rows = []
for name, orders in SYN.items():
    r = simulate({name: mk(orders)}, T)[name]
    ov, dup = checks(r[1])
    fmt = lambda L: ', '.join('%s %s @T%+.0fd' % (s[0], s[1], (s[2] - T).total_seconds() / 86400) for s in L) or '—'
    syn_rows.append((name, fmt(r[0]), fmt(r[1]), ov, dup))
    print('%-55s | base: %-40s | cutover: %-45s | overlap=%d dup60=%d' % (name, fmt(r[0]), fmt(r[1]), ov, dup))
json.dump(syn_rows, open(DD + 'syn_rows.json', 'w'), default=str)

# ---------------- historical-shifted simulation -----------------
po = json.load(open(W + 'joined2.json'))['po']; op = json.load(open(W + 'joined.json'))['op']
R = {r['id']: r for r in json.load(open('/tmp/claude-0/s/708334061734/scratchpad/exch/rows2.json'))}
def ufc(r): return any(d['type'] == 'discount_code' and d['value_type'] == 'fixed_amount' for d in r['da']) and any(not s.startswith('SHARED') for s in r['shapes'])
for r in po:
    x = R[r['id']]; r['t'] = TT(r['dt'])
    r['kind'] = 'ex0' if x['sub'] == 0 else ('ex1' if ufc(x) and (x['pct'] or 0) >= 0.5 else 'gen')
evb = collections.defaultdict(list); pob = collections.defaultdict(list)
for r in po:
    evb[r['pid']].append(dict(metric=PO_M, t=r['t'], props={'$value': r['value']})); pob[r['pid']].append(r)
for o in op:
    evb[o['pid']].append(dict(metric=OP_M, t=TT(o['dt']), props={'ProductID': o['prod'], 'Collections': o['coll']}))
for v in evb.values(): v.sort(key=lambda e: e['t'])
END = max(r['t'] for r in po)

def classify(os, T):
    pre = [o for o in os if o['t'] <= T]; post = [o for o in os if o['t'] > T]
    p5 = [o for o in post if o['value'] > 5]; ps = [o for o in post if o['value'] <= 5]
    if pre and not post: return 'pre-T only'
    if not pre and post:
        if p5: return 'post-T only (has >£5)'
        return 'post-T <=£5 only'
    if p5:
        return 'pre-T then post-T top-up exchange >£5 (no genuine)' if all(o['kind'] == 'ex1' for o in p5) else 'pre-T then post-T >£5 genuine'
    return 'pre-T then post-T <=£5 only'

def run_shift(T, lo, label):
    pids = sorted({r['pid'] for r in po if lo <= r['t'] <= END})
    sim = simulate(evb, T, pids=pids, trig_from=lo)
    cases = collections.defaultdict(lambda: collections.Counter())
    wrong_removed = []; overl = 0; dup = 0
    for pid in pids:
        os = [o for o in pob[pid] if o['t'] >= lo]
        c = classify(os, T); base, cut = sim[pid]
        C = cases[c]; C['profiles'] += 1
        ov, dp = checks(cut); overl += ov; dup += dp; C['overlap'] += ov; C['dup60'] += dp
        C['base v2 WB1'] += sum(1 for s in base if s[1] == 'WB1'); C['base v2 WB2'] += sum(1 for s in base if s[1] == 'WB2')
        C['cut v2 WB1'] += sum(1 for s in cut if s[0] == 'v2' and s[1] == 'WB1'); C['cut v2 WB2'] += sum(1 for s in cut if s[0] == 'v2' and s[1] == 'WB2')
        C['cut v3'] += sum(1 for s in cut if s[0] == 'v3')
        C['profiles w/ any winback base'] += bool(base); C['profiles w/ any winback cut'] += bool(cut)
        C['profiles losing all winback'] += bool(base) and not cut
        C['emails observed<=END base'] += sum(1 for s in base if s[2] <= END); C['emails observed<=END cut'] += sum(1 for s in cut if s[2] <= END)
        if c == 'pre-T only' and [s for s in base if s[0] == 'v2'] != [s for s in cut if s[0] == 'v2']:
            wrong_removed.append(pid)
        # max winback emails from day-60 messages per journey is structural (1 each)
    print('\n=== historical shift %s: T=%s, journeys from orders %s..%s (%d profiles)' % (label, T.isoformat(), lo.date(), END.date(), len(pids)))
    keys = ['profiles', 'base v2 WB1', 'base v2 WB2', 'cut v2 WB1', 'cut v2 WB2', 'cut v3', 'profiles w/ any winback base', 'profiles w/ any winback cut', 'profiles losing all winback', 'overlap', 'dup60']
    print('%-52s' % 'case', ' '.join('%8s' % k.replace('profiles', 'prof')[:8] for k in keys))
    for c in sorted(cases): print('%-52s' % c, ' '.join('%8d' % cases[c][k] for k in keys))
    print('pre-T-only profiles whose v2 sends changed (wrongly removed):', len(wrong_removed))
    print('overlap (v2 WB1 & v3 <60d apart):', overl, ' two day-60 winback emails <60d apart:', dup)
    return {c: dict(v) for c, v in cases.items()}, len(wrong_removed), overl, dup

res = {}
for T_, lo, lab in [(datetime(2026, 11, 15, 3, tzinfo=U), datetime(2026, 9, 15, tzinfo=U), 'A (task spec: orders from 15 Sep)'),
                    (datetime(2026, 11, 15, 3, tzinfo=U), datetime(2026, 8, 17, tzinfo=U), 'A90 (orders from T-90d so WB2 journeys included)'),
                    (datetime(2026, 10, 1, 3, tzinfo=U), datetime(2026, 7, 3, tzinfo=U), 'B (T=1 Oct, better observed)')]:
    res[lab] = run_shift(T_, lo, lab)

# exactness at T: shift actual orders to sit at T, T-1s, T+1s
print('\n=== real orders moved to T-1s / T / T+1s (first 300 profiles with a single >£5 order)')
Tz = datetime(2026, 11, 15, 3, tzinfo=U)
single = [p for p, os in pob.items() if len(os) == 1 and os[0]['value'] > 5][:300]
for off, lab in [(-S1, 'T-1s'), (0 * S1, 'T'), (S1, 'T+1s')]:
    cnt = collections.Counter()
    for p in single:
        dt = Tz + off - pob[p][0]['t']
        evs = [dict(e, t=e['t'] + dt) for e in evb[p]]
        b, c = simulate({p: evs}, Tz, pids=[p])[p]
        cnt[tuple(sorted(collections.Counter('%s-%s' % (s[0], s[1]) for s in c).items()))] += 1
    print(lab, dict(cnt))

# exchange consequence per month: <=£5 orders by profiles whose latest >£5 order is 0-90d earlier (would be in a v2 journey)
print('\n=== <=£5 orders placed while a v2 journey (last >£5 order within 90d) is open, by month')
pm = collections.Counter(); pm_need = collections.Counter()
for pid, os in pob.items():
    os = sorted(os, key=lambda r: r['t'])
    for i, o in enumerate(os):
        if o['value'] > 5: continue
        prev = [x for x in os[:i] if x['value'] > 5 and o['t'] - x['t'] <= 90 * D]
        if not prev: continue
        later5 = [x for x in os[i + 1:] if x['value'] > 5 and x['t'] - o['t'] <= 60 * D]
        pm[o['t'].strftime('%Y-%m')] += 1
        if not later5: pm_need[o['t'].strftime('%Y-%m')] += 1
print('all:', dict(sorted(pm.items()))); print('no >£5 repeat within 60d after:', dict(sorted(pm_need.items())))
json.dump(dict(shift=res, per_month=dict(pm), per_month_noreapeat=dict(pm_need)), open(DD + 'cutover_res.json', 'w'), default=str, indent=1)
