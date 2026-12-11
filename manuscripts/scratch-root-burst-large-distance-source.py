"""Larger periods at selected actual targets; no scan across fresh maxima."""
from pathlib import Path
from fractions import Fraction
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('source_probe',ROOT/'scratch-root-burst-prefix-distance-source.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def main():
    rows=[]
    for H,exponent in [(64,15),(128,80),(256,169)]:
        n=1<<H;Q,_=p.p.candidate_module.candidate(n)
        q=(1<<exponent)-1;t=Q.index(q)
        B=Fraction(sum(n-g for g in Q),n)
        for d in [4096,8192,16384]:
            D,_=p.distances(d,Q[:t]);summed=sum(D);v=[d*a-summed for a in D]
            V=max(map(abs,v));assert 64*(len(Q)+1)*V<=n
            assert all(g+v[(a+g)%d]-v[a]>0 for g in Q[:t] for a in range(d))
            source=v[:];costs=[]
            for j,g in enumerate(Q):
                v,L,S=step(v,g)
                if j<t:assert source==v and L==0
                costs.append(L)
            assert v==[0]*d
            density=Fraction(sum(costs),d)
            row=dict(H=H,d=d,targetIndex=t,targetExponent=exponent,sourceCap=str(V),
                     targetMoves=costs[t],wholeMovesPerN=str(density),
                     scansPerN=str(B),wholePeriodicToScans=float(density/B),
                     finiteLowerMovesPerN=str(density/4),passMoves=costs)
            rows.append(row)
            (ROOT/'scratch-root-burst-large-distance-source.json').write_text(
                json.dumps(dict(rows=rows,scope='Specific source full orbit, finite margin checked, no all-input upper.'),indent=2),encoding='utf-8')
            print(json.dumps({k:v for k,v in row.items() if k in ('H','d','targetMoves','wholePeriodicToScans')}),flush=True)


if __name__=='__main__':main()
