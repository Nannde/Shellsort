"""Exact target probes for twisted affine tents fixed by the full prefix.

Exploratory candidates use all earlier gaps for their amplitude bound. No
floating trigonometry, no prefix gaps omitted, no independent maxima summed.
"""
from pathlib import Path
import importlib.util
import json
from fractions import Fraction
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('probe',ROOT/'scratch-root-burst-gap-periodic-probe.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def main():
    output=[]
    for H in [64,128,256]:
        n=1<<H;Q,params=p.candidate_module.candidate(n)
        B=Fraction(sum(n-q for q in Q),n)
        best=[]
        for d in [16,64,256,1024]:
            h=[min(a,d-1-a) for a in range(d)]
            mean=Fraction(sum(h),d)
            rows=[]
            for index,q in enumerate(Q):
                # A sufficiently low source scale allows exact finite transfer.
                if q%d==0 or q>n//(64*(len(Q)+1)*d*d):
                    continue
                maxt=0;besttwist=0;bestscore=0
                for twist in range(1,d,2):
                    cap=None
                    for g in Q[:index]:
                        s=twist*g%d
                        drop=min(s,d-s,d//2-1)
                        if not drop:continue
                        limit=(g-1)//(d*drop)
                        cap=limit if cap is None else min(cap,limit)
                    if not cap:continue
                    s=twist*q%d
                    drop=min(s,d-s,d//2-1)
                    score=d*cap*drop-q
                    if score>bestscore:
                        bestscore,besttwist,maxt=score,twist,cap
                if bestscore<=0:
                    continue
                v=[int(d*maxt*(h[besttwist*a%d]-mean)) for a in range(d)]
                assert sum(v)==0
                assert len({(a+v[a])%d for a in range(d)})==d
                assert all(g+v[(a+g)%d]-v[a]>0 for g in Q[:index] for a in range(d))
                V=max(map(abs,v))
                assert 64*(len(Q)+1)*V<=n
                after,L,S=step(v,q)
                rows.append(dict(index=index,q=str(q),twist=besttwist,
                                 amplitude=maxt,V=str(V),targetMoves=L,
                                 targetMovesPerN=str(Fraction(L,d)),
                                 targetToWholeScans=float(Fraction(L,d)/B)))
            if rows:
                chosen=max(rows,key=lambda row:row['targetMoves'])
                row=dict(H=H,d=d,wordPasses=len(Q),testedTargets=len(rows),
                         chosen=chosen)
                best.append(row)
                print(json.dumps(row),flush=True)
        output+=best
    (ROOT/'scratch-root-burst-retained-tent-search.json').write_text(
        json.dumps(dict(rows=output,scope='Exact single-target full-prefix-fixed affine sources; finite transfer margin checked; no universal theorem.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
