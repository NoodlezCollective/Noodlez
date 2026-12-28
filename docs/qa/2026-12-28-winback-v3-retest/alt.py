exec(open('cutover.py').read().split('# ---------------- synthetic cases')[0])
src=open('cutover.py').read()
exec(src[src.index('# ---------------- historical-shift'):src.index('def run_shift')])
T=datetime(2026,11,15,3,tzinfo=U); lo=datetime(2026,9,15,tzinfo=U)
pids=sorted({r['pid'] for r in po if lo<=r['t']<=END})
sim=simulate(evb,T,v2_g=v2_group_alt,pids=pids,trig_from=lo)
C=collections.defaultdict(collections.Counter)
for p in pids:
    c=classify([o for o in pob[p] if o['t']>=lo],T); b,k=sim[p]; ov,dp=checks(k)
    C[c]['prof']+=1; C[c]['v2 after T']+=sum(1 for s in k if s[0]=='v2' and s[2]>T); C[c]['v3']+=sum(1 for s in k if s[0]=='v3'); C[c]['lose all']+=bool(b) and not k; C[c]['ov']+=ov; C[c]['dup']+=dp
    C[c]['v2 trig by post-T order']+=sum(1 for s in k if s[0]=='v2' and s[3]>T)
for c in sorted(C): print('%-52s'%c, dict(C[c]))
