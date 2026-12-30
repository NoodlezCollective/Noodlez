exec(open('sim30_cutover.py').read().split("for T in [")[0])
cfgs={'CURRENT saved (trigger $value>5 + flow group 3 kept)':V3,'RECOMMENDED (trigger filter removed, flow group 3 deleted)':v3new(None,with_cut=False)}
for name,DEF in cfgs.items():
  for mode in (False,True):
    MODE['value_broken']=mode
    c=collections.Counter(); nem=collections.Counter()
    for r in po:
        e=dict(metric='XteH8d',t=r['t'],props={'$value':r['value']}); prof=dict(events=evb[r['pid']],segments=set(),email_consent=True)
        res=K.run_flow(DEF,prof,e)
        if r['t']+60*D>END: continue
        nxt=[o for o in pob[r['pid']] if o is not r and r['t']<o['t']<=r['t']+60*D]
        g=[o for o in nxt if o['value']>5 and o['kind']=='gen']; x1=[o for o in nxt if o['value']>5 and o['kind']=='ex1']; sm=[o for o in nxt if o['value']<=5]
        trig='trigger<=£5' if r['value']<=5 else ('trigger top-up>£5' if r['kind']=='ex1' else 'trigger genuine>£5')
        cat='genuine repeat' if g else 'top-up only' if x1 else '<=£5 only' if sm else 'no other order'
        c[(trig,cat,'SENT' if res['sends'] else 'no send')]+=1
    print('\n##',name,'| $value filters', 'match nothing' if mode else 'work')
    for k in sorted(c): print('  ',k,c[k])
