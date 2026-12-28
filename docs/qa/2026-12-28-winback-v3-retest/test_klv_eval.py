import sys, json
sys.path.insert(0, '/tmp/claude-0/s/708334061734/scratchpad/day28d')
from klv_eval import eval_filter, run_flow, Unsupported
from datetime import datetime, timedelta, timezone
U = timezone.utc
NOW = datetime(2026, 12, 1, tzinfo=U)
D = timedelta(days=1)
def ev(m, t, **p): return dict(metric=m, t=t, props=p)
def pm(op, v, mf=None, tf=None, metric='OP'):
    return dict(type='profile-metric', metric_id=metric, measurement='count',
                measurement_filter=dict(type='numeric', operator=op, value=v),
                timeframe_filter=tf, metric_filters=mf or [])
L61 = dict(type='date', operator='in-the-last', unit='day', quantity=61)
BR = ['Bras', 'Curve Bras']
bra = ev('OP', NOW - 5 * D, ProductID=1, Collections=['Bras'])
sw = ev('OP', NOW - 5 * D, ProductID=2, Collections=['Shorts'])
old_sw = ev('OP', NOW - 70 * D, ProductID=2, Collections=['Shorts'])
ok = 0
def check(name, got, exp):
    global ok
    assert got == exp, (name, got, exp); ok += 1; print('PASS', name)

nonbra = pm('equals', 0, [dict(property='Collections', filter=dict(type='list', operator='not-contains-any', value=BR))], L61)
anyop = pm('greater-than-or-equal', 1, [], L61)
# AND across groups
F_and = dict(condition_groups=[dict(conditions=[anyop]), dict(conditions=[nonbra])])
check('AND bra only -> True', eval_filter(F_and, dict(events=[bra]), NOW), True)
check('AND bra+shapewear -> False', eval_filter(F_and, dict(events=[bra, sw]), NOW), False)
check('AND no events -> False', eval_filter(F_and, dict(events=[]), NOW), False)
check('timeframe: shapewear 70d ago ignored', eval_filter(F_and, dict(events=[bra, old_sw]), NOW), True)
# OR within group: same two conditions in ONE group
F_or = dict(condition_groups=[dict(conditions=[anyop, nonbra])])
check('OR group: no events -> True (count=0 satisfies 2nd)', eval_filter(F_or, dict(events=[]), NOW), True)
check('OR group: bra+shapewear -> True (1st satisfied)', eval_filter(F_or, dict(events=[bra, sw]), NOW), True)
# metric_filters ANDed within one event
mf2 = [dict(property='Collections', filter=dict(type='list', operator='not-contains-any', value=BR)),
       dict(property='ProductID', filter=dict(type='numeric', operator='not-equals', value=2))]
F_ex = dict(condition_groups=[dict(conditions=[pm('equals', 0, mf2, L61)])])
check('exclusion list: shapewear pid 2 excluded -> True', eval_filter(F_ex, dict(events=[sw]), NOW), True)
check('exclusion list: other pid -> False', eval_filter(F_ex, dict(events=[ev('OP', NOW - D, ProductID=3, Collections=[])]), NOW), False)
# numeric ops
for op, v, exp in [('greater-than', 5, False), ('greater-than-or-equal', 5, True), ('less-than', 5, False),
                   ('less-than-or-equal', 5, True), ('equals', 5, True), ('not-equals', 5, False)]:
    f = dict(condition_groups=[dict(conditions=[pm('greater-than-or-equal', 1,
            [dict(property='$value', filter=dict(type='numeric', operator=op, value=v))], None, 'PO')])])
    check('numeric %s %s on 5.0' % (op, v), eval_filter(f, dict(events=[ev('PO', NOW - D, **{'$value': 5.0})]), NOW), exp)
# string op
fs = dict(condition_groups=[dict(conditions=[pm('equals', 1, [dict(property='Name', filter=dict(type='string', operator='equals', value='x'))])])])
check('string equals', eval_filter(fs, dict(events=[ev('OP', NOW - D, Name='x')]), NOW), True)
# timeframes
T = datetime(2026, 11, 15, 3, tzinfo=U)
after = dict(type='date', operator='after', date=T.isoformat())
fa = dict(condition_groups=[dict(conditions=[pm('equals', 0, [], after, 'PO')])])
check('after T: order at T exactly not counted', eval_filter(fa, dict(events=[ev('PO', T)]), NOW), True)
check('after T: order T+1s counted', eval_filter(fa, dict(events=[ev('PO', T + timedelta(seconds=1))]), NOW), False)
check('after T: future event beyond now ignored', eval_filter(fa, dict(events=[ev('PO', NOW + D)]), NOW), True)
bet = dict(type='date', operator='between-static', start='2026-11-01T00:00:00+00:00', end='2026-11-30T00:00:00+00:00')
fb = dict(condition_groups=[dict(conditions=[pm('equals', 1, [], bet, 'PO')])])
check('between-static', eval_filter(fb, dict(events=[ev('PO', T), ev('PO', NOW - 40 * D)]), NOW), True)
bef = dict(type='date', operator='before', date=T.isoformat())
check('before', eval_filter(dict(condition_groups=[dict(conditions=[pm('equals', 1, [], bef, 'PO')])]), dict(events=[ev('PO', T - D), ev('PO', T)]), NOW), True)
# flow-start excludes trigger itself
fsf = dict(condition_groups=[dict(conditions=[pm('equals', 0, [], dict(type='date', operator='flow-start'), 'PO')])])
check('flow-start excludes trigger event', eval_filter(fsf, dict(events=[ev('PO', T)]), NOW, flow_start=T), True)
check('flow-start counts later order', eval_filter(fsf, dict(events=[ev('PO', T), ev('PO', T + D)]), NOW, flow_start=T), False)
# consent / segment
fc = dict(condition_groups=[dict(conditions=[dict(type='profile-group-membership', is_member=False, group_ids=['S'])]),
                            dict(conditions=[dict(type='profile-marketing-consent', consent=dict(channel='email', can_receive_marketing=True))])])
check('consented, not sunset', eval_filter(fc, dict(events=[], segments=set(), email_consent=True), NOW), True)
check('sunset member', eval_filter(fc, dict(events=[], segments={'S'}, email_consent=True), NOW), False)
check('no consent', eval_filter(fc, dict(events=[], segments=set(), email_consent=False), NOW), False)
# unknown types raise
try:
    eval_filter(dict(condition_groups=[dict(conditions=[dict(type='weird')])]), dict(events=[]), NOW); raise SystemExit('no raise')
except Unsupported:
    check('unsupported condition raises', True, True)
print('ALL %d TESTS PASSED' % ok)
# run_flow: message additional filter skips but continues; flow filter exits
F = dict(triggers=[dict(type='metric', id='PO', trigger_filter=None)],
         profile_filter=dict(condition_groups=[dict(conditions=[dict(type='profile-group-membership', is_member=False, group_ids=['S'])])]),
         entry_action_id='1', actions=[
    dict(id='1', type='time-delay', data=dict(unit='days', value=60), links=dict(next='2')),
    dict(id='2', type='send-email', data=dict(message=dict(name='WB1', additional_filters=fsf)), links=dict(next='3')),
    dict(id='3', type='time-delay', data=dict(unit='days', value=30), links=dict(next='4')),
    dict(id='4', type='send-email', data=dict(message=dict(name='WB2', additional_filters=None)), links=dict(next=None))])
tr = ev('PO', T)
r1 = run_flow(F, dict(events=[tr], segments=set()), tr)
check('run_flow no repeat: WB1+WB2', [s[1] for s in r1['sends']], ['WB1', 'WB2'])
r2 = run_flow(F, dict(events=[tr, ev('PO', T + 10 * D)], segments=set()), tr)
check('run_flow repeat: WB1 skipped, WB2 still sent (no filter)', ([s[1] for s in r2['sends']], [s[1] for s in r2['skipped']]), (['WB2'], ['WB1']))
r3 = run_flow(F, dict(events=[tr], segments={'S'}), tr)
check('run_flow sunset: not entered', r3['exit_reason'], 'flow filter at entry')
print('ALL %d TESTS PASSED' % ok)
