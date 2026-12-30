import copy, collections, json
exec(open('sim30_sum_rules.py').read().split("for mode in (False,True):")[0])
MODE['value_broken']=True
V2=json.load(open('/tmp/claude-0/s/708334061734/scratchpad/day28d/raw_v2.json'))['result']['data']['attributes']['definition']
PO='XteH8d'
def pm(meas,op,val,tf): return {"type":"profile-metric","metric_id":PO,"measurement":meas,"measurement_filter":{"type":"numeric","operator":op,"value":val},"timeframe_filter":tf,"metric_filters":None}
SUM61={"conditions":[pm("sum","greater-than",5,{"type":"date","operator":"in-the-last","unit":"day","quantity":61})]}
def v3new(T, with_cut=True):
    d=copy.deepcopy(V3); d['triggers'][0]['trigger_filter']=None
    d['profile_filter']['condition_groups']=d['profile_filter']['condition_groups'][:2]   # delete group 3
    if with_cut: d['profile_filter']['condition_groups'].append({"conditions":[pm("count","greater-than-or-equal",1,{"type":"date","operator":"after","date":T.isoformat()})]})
    for a in d['actions']:
        if a['type']=='send-email': a['data']['message']['additional_filters']['condition_groups'].append(SUM61)
    return d
def v2cut(T):
    d=copy.deepcopy(V2); d['profile_filter']['condition_groups'].append({"conditions":[pm("count","equals",0,{"type":"date","operator":"after","date":T.isoformat()})]}); return d
json.dump(dict(SUM61=SUM61),open('sum61.json','w'))
U=timezone.utc
def run(T, v3_from, lo):
    A=v2cut(T); B=v3new(T)
    res=collections.Counter(); dups=[]; gaps=[]
    pids=sorted({r['pid'] for r in po if lo<=r['t']<=END})
    for pid in pids:
        prof=dict(events=evb[pid],segments=set(),email_consent=True)
        sends=[]; base=[]
        for r in pob[pid]:
            if r['t']<lo: continue
            e=dict(metric=PO,t=r['t'],props={'$value':r['value']})
            for s in K.run_flow(V2,prof,e)['sends']: base.append(('v2',s[1][:3],s[2],r))
            for s in K.run_flow(A,prof,e)['sends']: sends.append(('v2',s[1][:3],s[2],r))
            if r['t']>=v3_from:
                for s in K.run_flow(B,prof,e)['sends']: sends.append(('v3',s[1][:3],s[2],r))
        d60=sorted([s for s in sends if s[1] in ('WB1','WB3') or s[0]=='v3'],key=lambda s:s[2])
        for i in range(1,len(d60)):
            if d60[i][2]-d60[i-1][2]<60*D: dups.append((d60[i-1][0],d60[i][0])); 
        # v2 + v3 within 60d
        # gap: genuine >5 order at/after T, no other order within 60d after, horizon ok -> must have a v3 send
        for r in pob[pid]:
            if r['t']<lo or r['t']+60*D>END: continue
            later=[o for o in pob[pid] if r['t']<o['t']<=r['t']+60*D]
            if r['kind']=='gen' and r['value']>5 and not later:
                got=[s for s in sends if s[3] is r]
                if r['t']>T and not any(s[0]=='v3' for s in got): gaps.append(('post-T genuine without v3',r['t']))
                if r['t']<=T and not any(s[0]=='v2' and s[1]=='WB1' for s in got): gaps.append(('pre-T genuine without v2 WB1',r['t']))
                res['post-T genuine journeys' if r['t']>T else 'pre-T genuine journeys']+=1
                if any(s[0]=='v2' for s in got) and r['t']>T: res['post-T order got v2 (should be 0)']+=1
        res['v2 sends baseline']+=len(base); res['v2 sends with cutover']+=sum(1 for s in sends if s[0]=='v2'); res['v3 sends']+=sum(1 for s in sends if s[0]=='v3')
    return res, collections.Counter(dups), collections.Counter(g[0] for g in gaps)
for T in [datetime(2026,10,1,tzinfo=U),datetime(2026,10,27,tzinfo=U)]:
    r,du,ga=run(T,T-7*D,T-90*D)
    print('\nT',T.date(),dict(r)); print('  day-60 emails <60d apart:',dict(du)); print('  gaps:',dict(ga))
