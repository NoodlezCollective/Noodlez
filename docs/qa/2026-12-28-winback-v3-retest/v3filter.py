exec(open('cutover.py').read().split('# ---------------- synthetic cases')[0])
src=open('cutover.py').read()
exec(src[src.index('# ---------------- historical-shift'):src.index('def run_shift')])
c=collections.Counter(); bad=[]; persend=collections.Counter()
for r in po:
    e=dict(metric=PO_M,t=r['t'],props={'$value':r['value']})
    prof=dict(events=evb[r['pid']],segments=set(),email_consent=True)
    res=run_flow(V3,prof,e)
    if r['value']<=5:
        c['<=£5 trigger: entered=%s'%res['entered']]+=1; continue
    if r['t']+60*D>END: continue
    nxt=[o for o in pob[r['pid']] if o is not r and r['t']<o['t']<=r['t']+60*D]
    g=[o for o in nxt if o['value']>5 and o['kind']=='gen']; x1=[o for o in nxt if o['value']>5 and o['kind']=='ex1']
    x0=[o for o in nxt if o['value']>5 and o['kind']=='ex0']; sm=[o for o in nxt if o['value']<=5]
    cat_='genuine >£5 repeat' if g else 'top-up exchange >£5 only' if x1 else 'zero-subtotal order >£5 only' if x0 else '<=£5 exchange/replacement only' if sm else 'no other order'
    sent=bool(res['sends']); c[(cat_,'sent' if sent else 'exit:'+str(res['exit_reason']))]+=1
    exp = not (g or x1 or x0)
    if sent!=exp: bad.append(r['name'])
for k in sorted(c,key=str): print(k,c[k])
print('expected-vs-evaluator disagreements:',len(bad),bad[:5])
# consent / sunset synthetic
e=dict(metric=PO_M,t=datetime(2026,10,1,tzinfo=U),props={'$value':40})
for seg,cons in [(set(),True),({'UcpjR4'},True),(set(),False)]:
    print('sunset=%s consent=%s ->'%(bool(seg),cons), run_flow(V3,dict(events=[e],segments=seg,email_consent=cons),e)['exit_reason'] or 'sent')
# sunset joined after entry: flow filter re-checked at day 60
