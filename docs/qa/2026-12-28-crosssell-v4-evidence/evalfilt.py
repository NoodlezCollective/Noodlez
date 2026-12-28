"""Evaluate a Klaviyo message-level additional_filters JSON (read from file) at send time over historical deliveries.
Usage: python3 evalfilt.py <filters.json>   (file may be a raw additional_filters object or a get_flow_action response)"""
import json,glob,collections,sys,statistics
from datetime import datetime,timedelta
P=datetime.fromisoformat; C=collections.Counter; D=timedelta(days=1)
S='/tmp/claude-0/s/708334061734/scratchpad/'
raw=json.load(open(sys.argv[1]))
def find_af(o):
    if isinstance(o,dict):
        if 'additional_filters' in o: return o['additional_filters']
        if 'condition_groups' in o: return o
        for v in o.values():
            r=find_af(v)
            if r is not None: return r
    return None
AF=find_af(raw)
MEM={'SJPazY':set(json.load(open(S+'day28d/sjpazy_members.json')))}
R={r['name']:r for r in json.load(open(S+'exch/rows2.json'))}
def ufc(r): return any(d['type']=='discount_code' and d['value_type']=='fixed_amount' for d in r['da']) and any(not s.startswith('SHARED') for s in r['shapes'])
for r in R.values():
    r['ex0']=r['sub']==0; r['ex1']=(not r['ex0']) and ufc(r) and (r['pct'] or 0)>=0.5
po=json.load(open(S+'wb3qa/joined2.json'))['po']
for o in po:
    o['t']=P(o['dt']); r=R.get(o['name'])
    o['cls']='ex0' if r and r['ex0'] else ('topup' if r and r['ex1'] else 'gen')
    o['props']={'$value':o['value'] or 0,'Total Discounts':(float(r['tdisc']) if r and r['tdisc'] is not None else None)}
POMAX=max(o['t'] for o in po)
byp=collections.defaultdict(list)
for o in po: byp[o['pid']].append(o)
oidmap={o['oid']:o for o in po if o['oid']}
OPS={'equals':lambda a,b:a==b,'not-equals':lambda a,b:a!=b,'greater-than':lambda a,b:a>b,'greater-than-or-equal':lambda a,b:a>=b,'less-than':lambda a,b:a<b,'less-than-or-equal':lambda a,b:a<=b}
def mf_ok(o,mfs):
    for m in mfs or []:
        f=m['filter']; v=o['props'].get(m['property'])
        if v is None: return False
        if f['type']!='numeric': raise SystemExit('unsupported filter '+json.dumps(f))
        if not OPS[f['operator']](float(v),f['value']): return False
    return True
def cond_ok(c,pid,at,flow_start):
    if c['type']=='profile-group-membership':
        mem=any(pid in MEM.get(g,set()) for g in c['group_ids'])
        return mem==c['is_member']
    if c['type']=='profile-metric':
        assert c['metric_id']=='XteH8d' and c['measurement']=='count'
        tf=c['timeframe_filter']
        if tf['operator']=='in-the-last':
            assert tf['unit']=='day'; lo=at-tf['quantity']*D
        elif tf['operator']=='flow-start': lo=flow_start
        else: raise SystemExit('tf '+json.dumps(tf))
        hits=[o for o in byp[pid] if lo<=o['t']<=at and (tf['operator']!='flow-start' or o['t']>lo) and mf_ok(o,c.get('metric_filters'))]
        return OPS[c['measurement_filter']['operator']](len(hits),c['measurement_filter']['value']), hits
    raise SystemExit('unsupported cond '+c['type'])
def groups_eval(af,pid,at,fs):
    """AND across groups, OR within a group. returns (pass, list of failing (gi,hits))"""
    fails=[]
    for gi,g in enumerate((af or {}).get('condition_groups',[])):
        okg=False;hs=[]
        for c in g['conditions']:
            r=cond_ok(c,pid,at,fs)
            ok,h=(r if isinstance(r,tuple) else (r,[]))
            if ok: okg=True
            hs+=h
        if not okg: fails.append((gi,hs))
    return not fails, fails
FLOW_FILTER={'condition_groups':[{'conditions':[{'type':'profile-metric','metric_id':'XteH8d','measurement':'count','measurement_filter':{'type':'numeric','operator':'equals','value':0},'timeframe_filter':{'type':'date','operator':'flow-start'},'metric_filters':None}]}]}  # live flow filter group 1 (UcpjR4 group not modelled: identical in both arms)
ev=[];ids=set()
for f in glob.glob(S+'day28/dsx/e*.json'):
    for e in json.load(open(f))['result']['data']:
        if e['id'] in ids: continue
        ids.add(e['id']);a=e['attributes'];p=a['event_properties']
        ev.append(dict(id=e['id'],T=P(a['datetime']),pid=e['relationships']['profile']['data']['id'],oid=str(p.get('$event_id','')).split(':')[0]))
ev.sort(key=lambda x:x['T'])
for x in ev:
    x['S']=x['T']+14*D; o=oidmap.get(x['oid']); x['cls']=o['cls'] if o else 'unk'; x['o']=o
def run(af,start=None,end=None,reentry=True):
    last={};out=[]
    for x in ev:
        if start and x['T']<start: continue
        if end and x['T']>=end: continue
        if reentry and x['pid'] in last and x['T']-last[x['pid']]<30*D: continue
        last[x['pid']]=x['T']
        okf,_=groups_eval(FLOW_FILTER,x['pid'],x['S'],x['T'])
        if not okf: continue                       # already excluded by live flow filter (bought since entry)
        ok,fails=groups_eval(af,x['pid'],x['S'],x['T'])
        out.append((x,ok,fails))
    return out
if __name__=='__main__':
    print('additional_filters evaluated:',json.dumps(AF))
    print('deliveries',len(ev),'range',ev[0]['T'].date(),ev[-1]['T'].date(),'PO max',POMAX)
    res=run(AF)
    base=[r for r in res]; rem=[r for r in res if not r[1]]
    print('STEADY STATE (30d re-entry, whole history): baseline XS1 recipients',len(base),'removed by additional_filters',len(rem),C(r[0]['cls'] for r in rem))
    bygroup=C();
    for x,ok,fails in rem: bygroup[tuple(g for g,_ in fails)]+=1
    print(' removals by failing group(s) (0=X $value<=5, 1=Y disc>=20&val<=30, 2=Z SJPazY):',dict(bygroup))
    # wrongly-excluded genuine: removal triggered only by genuine (non-exchange) orders
    wrong=[];genrem=[]
    for x,ok,fails in rem:
        trig=[o for _,hs in fails for o in hs]
        if x['cls']=='gen': genrem.append((x,trig))
        if trig and all(o['cls']=='gen' for o in trig): wrong.append((x,trig))
    print(' genuine-delivery removals:',len(genrem))
    for x,trig in genrem:
        print('   delivery',x['T'].date(),'triggering orders (cls, days rel to delivery, value, disc):',[(o['cls'],round((o['t']-x['T']).total_seconds()/86400,1),o['props']['$value'],o['props']['Total Discounts']) for o in trig])
    print(' removals triggered ONLY by genuine orders (wrongful):',len(wrong))
    for x,trig in wrong: print('   ',x['T'].date(),[(round((o['t']-x['T']).total_seconds()/86400,1),o['props']['$value'],o['props']['Total Discounts']) for o in trig])
    # genuine orders matching rule (potential false-positive triggers)
    gm=C()
    for o in po:
        if o['cls']!='gen': continue
        if mf_ok(o,[{'property':'$value','filter':{'type':'numeric','operator':'less-than-or-equal','value':5}}]): gm['gen order $value<=5']+=1
        if o['props']['Total Discounts'] is not None and mf_ok(o,[{'property':'Total Discounts','filter':{'type':'numeric','operator':'greater-than-or-equal','value':20}},{'property':'$value','filter':{'type':'numeric','operator':'less-than-or-equal','value':30}}]): gm['gen order disc>=20 & value<=30']+=1
    print(' genuine orders (all history) that match a rule:',dict(gm))
    m=collections.defaultdict(C)
    for x,ok,fails in res:
        mo=x['T'].strftime('%Y-%m'); m[mo]['recv_base']+=1
        if not ok: m[mo]['removed_'+x['cls']]+=1
    print(' monthly (by delivery month):')
    for mo in sorted(m): print('  ',mo,dict(m[mo]))
    # FIRST-MONTH (flow newly started, no prior entries -> no re-entry protection)
    print('FIRST 30 DAYS AFTER A FLOW START (proxy start dates):')
    for sd in ('2026-09-16','2026-10-16','2026-11-16'):
        s=P(sd+'T00:00:00+00:00'); r1=run(AF,start=s,end=s+30*D)
        ss=[r for r in run(AF) if s<=r[0]['T']<s+30*D]
        exr=lambda rr:sum(1 for x,ok,_ in rr if x['cls']!='gen' and ok)
        print('  start',sd,': exchange/top-up deliveries that WOULD get XS1 with no filter: first-month',sum(1 for x,ok,_ in r1 if x['cls']!='gen'),'vs steady-state',sum(1 for x,ok,_ in ss if x['cls']!='gen'),
              '| removed by filter first-month',sum(1 for x,ok,_ in r1 if not ok),C(x['cls'] for x,ok,_ in r1 if not ok),'steady',sum(1 for x,ok,_ in ss if not ok),
              '| exch still receiving after filter first-month',exr(r1),'steady',exr(ss))
    # actual v4 period
    s=P('2026-12-16T00:00:00+00:00'); r1=run(AF,start=s)
    print('ACTUAL v4 (entries since 2026-12-16):',len(r1),'entries passing flow filter at send (sends due',min((x['S'] for x,_,_ in r1),default=None),'->'+str(max((x['S'] for x,_,_ in r1),default=None))+'; order data only to',POMAX.date(),') removed',sum(1 for _,ok,_ in r1 if not ok),C(x['cls'] for x,ok,_ in r1 if not ok))
    # 180 reconciliation
    g=[x for x in ev if x['cls']=='gen']
    rawA=[x for x in g if any(o['props']['$value']<=5 and x['T']-45*D<=o['t']<=x['S'] for o in byp[x['pid']])]
    Ealready=[x for x in rawA if any(x['T']<o['t']<=x['S'] for o in byp[x['pid']])]
    print('RECONCILE: genuine deliveries with a <=£5 order within 45d before..send (raw, old definition):',len(rawA),'already excluded by live "no order since flow start":',len(Ealready),'remaining',len(rawA)-len(Ealready))
    rawA2=[x for x in g if any(o['props']['$value']<=5 and x['S']-45*D<=o['t']<=x['S'] for o in byp[x['pid']])]
    E2=[x for x in rawA2 if any(x['T']<o['t']<=x['S'] for o in byp[x['pid']])]
    print('  send-time window [S-45,S]:',len(rawA2),'already excluded',len(E2),'remaining',len(rawA2)-len(E2))
