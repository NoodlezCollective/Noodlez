# Local prediction of the 29 Dec TEST segment counts (prints counts only). Inputs: session scratchpad (personal data, not committed).
import json,sys,collections
sys.argv=["x","/home/user/Noodlez/docs/qa/2026-12-28-crosssell-v4-evidence/proposed_corrected_additional_filters.json"]
exec(open('/home/user/Noodlez/docs/qa/2026-12-28-crosssell-v4-evidence/evalfilt2.py').read().split("if __name__ == '__main__':")[0])
from datetime import datetime,timezone
now=datetime.now(timezone.utc)
for lab,lo in (('now-45d',now-45*D),('midnight-45d (London=UTC)',now.replace(hour=0,minute=0,second=0,microsecond=0)-45*D),('midnight-44d',now.replace(hour=0,minute=0,second=0,microsecond=0)-44*D),('midnight-46d',now.replace(hour=0,minute=0,second=0,microsecond=0)-46*D)):
    s1=s2=s3=0; d=collections.Counter()
    for pid,os in byp.items():
        h=[o for o in os if o['t']>=lo and o['props']['Total Discounts'] is not None and o['props']['Total Discounts']>=20]
        if not h: continue
        sm=round(sum(o['props']['$value'] for o in h),2); s3+=1
        if sm<=30: s1+=1; d[tuple(sorted(o['cls'] for o in h))]+=1
        else: s2+=1
    print(lab,lo,'S1 excl(count>=1 & sum<=30)',s1,'S2 sum>30',s2,'S3 count>=1',s3,'| S1 composition',dict(d))
K=json.load(open('/tmp/claude-0/s/708334061734/scratchpad/d29x/seg_S1_ids.json'))['result']
kid={p['id'] for p in K['data']}; print('klaviyo ids',len(kid),'next page', K['links'].get('next') is not None)
lo=now.replace(hour=0,minute=0,second=0,microsecond=0)-45*D
loc=set()
for pid,os in byp.items():
    h=[o for o in os if o['t']>=lo and (o['props']['Total Discounts'] or 0)>=20]
    if h and round(sum(o['props']['$value'] for o in h),2)<=30: loc.add(pid)
print('local',len(loc),'intersection',len(loc&kid),'klaviyo-only',len(kid-loc),'local-only',len(loc-kid))
