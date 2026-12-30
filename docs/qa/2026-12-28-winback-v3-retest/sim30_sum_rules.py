import sys, json, collections, copy
sys.path.insert(0,'/tmp/claude-0/s/708334061734/scratchpad/day28d')
import klv_eval as K
from datetime import datetime, timedelta, timezone
BK='/home/user/Noodlez/docs/klaviyo-backups/'
MODE={'value_broken':False}
_orig=K.eval_condition
def ec(c,prof,now,fs,tp=None):
    if c['type']=='profile-metric':
        mfs=c.get('metric_filters') or []
        if MODE['value_broken'] and any(m['property']=='$value' for m in mfs):
            n=0; return K.num_cmp(c['measurement_filter']['operator'],n,c['measurement_filter']['value'])
        tot=0.0;n=0
        for e in prof['events']:
            if e['metric']!=c['metric_id'] or not K.in_timeframe(c.get('timeframe_filter'),e['t'],now,fs): continue
            if all(K.value_filter(m['filter'],e['props'].get(m['property'])) for m in mfs):
                n+=1; tot+=float(e['props'].get('$value') or 0)
        v = n if c.get('measurement','count')=='count' else round(tot,2)
        return K.num_cmp(c['measurement_filter']['operator'],v,c['measurement_filter']['value'])
    return _orig(c,prof,now,fs,tp)
K.eval_condition=ec
fl=json.load(open(BK+'2026-12-30/V8dQMa_flow_level_before.json'))
acts=[]
for a in ['130265041','130265042','130265043','130265044','130265045','130265046']:
    f=BK+f'2026-12-30/V8dQMa_{a}_after.json'
    import os
    d=json.load(open(f if os.path.exists(f) else BK+f'2026-12-30/V8dQMa_{a}_before.json'))['definition']
    acts.append(dict(id=d['id'],type=d['type'],data=d['data'],links=d['links']))
V3=dict(triggers=fl['triggers'],profile_filter=fl['profile_filter'],entry_action_id=fl['entry_action_id'],actions=acts)
old=json.load(open(BK+'2026-12-28/V8dQMa_current.json'))['get_flow']['result']['data']['attributes']['definition']
oa={a['id']:a for a in old['actions']}
print('splits identical to 28 Dec definition:',all(oa[i]['data']==next(a for a in acts if a['id']==i)['data'] for i in ['130265042','130265044']))
# data (same as cutover.py)
W='/tmp/claude-0/s/708334061734/scratchpad/wb3qa/'
TT=datetime.fromisoformat; D=timedelta(days=1)
po=json.load(open(W+'joined2.json'))['po']; op=json.load(open(W+'joined.json'))['op']
R={r['id']:r for r in json.load(open('/tmp/claude-0/s/708334061734/scratchpad/exch/rows2.json'))}
def ufc(r): return any(d['type']=='discount_code' and d['value_type']=='fixed_amount' for d in r['da']) and any(not s.startswith('SHARED') for s in r['shapes'])
for r in po:
    x=R[r['id']]; r['t']=TT(r['dt']); r['kind']='ex0' if x['sub']==0 else ('ex1' if ufc(x) and (x['pct'] or 0)>=0.5 else 'gen')
evb=collections.defaultdict(list); pob=collections.defaultdict(list)
for r in po: evb[r['pid']].append(dict(metric='XteH8d',t=r['t'],props={'$value':r['value']})); pob[r['pid']].append(r)
for o in op: evb[o['pid']].append(dict(metric='VENPBJ',t=TT(o['dt']),props={'ProductID':o['prod'],'Collections':o['coll']}))
for v in evb.values(): v.sort(key=lambda e:e['t'])
END=max(r['t'] for r in po)
for mode in (False,True):
    MODE['value_broken']=mode
    c=collections.Counter(); nem=collections.Counter(); bad=[]
    for r in po:
        e=dict(metric='XteH8d',t=r['t'],props={'$value':r['value']})
        prof=dict(events=evb[r['pid']],segments=set(),email_consent=True)
        res=K.run_flow(V3,prof,e)
        if r['value']<=5: c[('trigger <=£5', 'entered' if res['entered'] else 'not entered')]+=1; continue
        if r['kind']!='gen': c[('trigger is exchange/top-up >£5 ('+r['kind']+')','entered' if res['entered'] else 'not entered')]+=1
        nem[len(K.run_flow(V3,prof,e,check_flow_filter=False)['sends'])]+=1
        if r['t']+60*D>END: continue
        nxt=[o for o in pob[r['pid']] if o is not r and r['t']<o['t']<=r['t']+60*D]
        g=[o for o in nxt if o['value']>5 and o['kind']=='gen']; x1=[o for o in nxt if o['value']>5 and o['kind']=='ex1']
        x0=[o for o in nxt if o['value']>5 and o['kind']=='ex0']; sm=[o for o in nxt if o['value']<=5]
        cat='genuine >£5 repeat' if g else 'top-up >£5 only' if x1 else 'zero-subtotal >£5 only' if x0 else '<=£5 only' if sm else 'no other order'
        sent=bool(res['sends']); c[(cat,'sent' if sent else 'no send: '+str(res['exit_reason'] or 'skipped by message filter'))]+=1
        if sent != (not (g or x1 or x0)): bad.append(r['pid'])
    print('\n=== $value metric_filters', 'match NOTHING (observed segment behaviour)' if mode else 'work as written')
    for k in sorted(c,key=str): print(' ',k,c[k])
    print('  emails per journey (flow filters off, all >£5 triggers):',dict(nem))
    print('  disagreements vs expected:',len(bad))
