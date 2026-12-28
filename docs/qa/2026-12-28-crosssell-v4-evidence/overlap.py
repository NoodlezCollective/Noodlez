import sys,json,collections
sys.argv=['x','saved_129040594.json']
exec(open('evalfilt.py').read().split("if __name__=='__main__':")[0])
from datetime import datetime
s=P('2026-12-16T00:00:00+00:00'); cut=P('2026-11-13T00:00:00+00:00')
v4=run(AF,start=s)   # entries since v4 live, passing v4 flow filter at XS1 send
v4ok={x['id']:x for x,ok,_ in v4 if ok}
# SL2sGn as configured: group2 = Delivered Shipment count==0 after 2026-11-13 -> trigger delivery itself is after cutoff -> blocked
cfg=[x for x in ev if x['T']>=s and not any(y['pid']==x['pid'] and y['T']>cut and y['T']<=x['T'] for y in [x])]
print('SL2sGn as configured: deliveries since 16 Dec that pass gate:',len(cfg))
# hypothetical: gate removed, no re-entry limit, filter = no order T..T+21
both=[];late=0
for i,x in v4ok.items():
    S2=x['T']+21*D
    if any(x['T']<o['t']<=S2 for o in byp[x['pid']]): continue
    both.append(x)
inc=[x for x in both if x['T']+21*D<=POMAX]
print('HYPOTHETICAL gate removed: v4 XS1 recipients since 16 Dec',len(v4ok),'who would also get PP2 7 days later (orders known to',POMAX.date(),'):',len(both))
c=collections.Counter((x['T']+14*D).date() for x in both); c2=collections.Counter((x['T']+21*D).date() for x in both)
print(' first XS1 sends',sorted(c.items())[:3],' first duplicate PP2 dates',sorted(c2.items())[:3])
print(' per-day avg deliveries Dec 16-24:',round(len([x for x in ev if x['T']>=s])/9,1))
