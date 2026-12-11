"""Prefix-fixed multi-root distance envelopes and complete original orbits.

Min of translated distance potentials respects all retained constraints.
Each source is initialized once; no envelope reset between passes.
"""
from pathlib import Path
from fractions import Fraction
import importlib.util
import json
import random
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('source_probe',ROOT/'scratch-root-burst-prefix-distance-source.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def main():
    rng=random.Random(20261011338);results=[]
    for H,exponent,d in [(64,15,512),(128,80,512),(256,169,512),
                         (128,80,2048)]:
        n=1<<H;Q,_=p.p.candidate_module.candidate(n);t=Q.index((1<<exponent)-1)
        D,_=p.distances(d,Q[:t]);span=max(D);B=Fraction(sum(n-q for q in Q),n)
        rows=[]
        for rootcount in [2,4,8,16]:
            for trial in range(2):
                roots=rng.sample(range(d),rootcount)
                offsets=[rng.randrange(max(1,span//(rootcount+1))) for _ in roots]
                F=[min(D[(a-b)%d]+c for b,c in zip(roots,offsets)) for a in range(d)]
                v=[d*a-sum(F) for a in F];V=max(map(abs,v))
                assert 64*(len(Q)+1)*V<=n
                assert all(g+v[(a+g)%d]-v[a]>0 for g in Q[:t] for a in range(d))
                source=v[:];costs=[]
                for j,q in enumerate(Q):
                    v,L,S=step(v,q)
                    if j<t:assert source==v and L==0
                    costs.append(L)
                assert v==[0]*d
                density=Fraction(sum(costs),d)
                row=dict(rootCount=rootcount,trial=trial,roots=roots,
                         offsets=[str(x) for x in offsets],cap=str(V),
                         periodicMovesPerN=str(density),wholePeriodicToScans=float(density/B),
                         passMoves=costs)
                rows.append(row)
        worst=max(rows,key=lambda a:Fraction(a['periodicMovesPerN']))
        result=dict(H=H,d=d,sourceIndex=t,targetExponent=exponent,
                    scansPerN=str(B),rows=rows,worstWholePeriodicToScans=worst['wholePeriodicToScans'],
                    worstRootCount=worst['rootCount'])
        results.append(result)
        (ROOT/'scratch-root-burst-multiroot-source-probe.json').write_text(
            json.dumps(dict(rows=results,scope='Specific multi-root envelope original orbits only, finite lower margin not upper.'),indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in result.items() if k not in ('rows','scansPerN')}),flush=True)


if __name__=='__main__':main()
