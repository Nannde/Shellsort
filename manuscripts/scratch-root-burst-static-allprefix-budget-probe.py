"""Finite all-input static budgets for every actual retained candidate prefix.

Exact semigroup closure below N; no actual-cost lower from summed caps.
Registered half-hole lemma is reused, not its verifier or audit.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import sys

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def main():
    constructor=candidate
    basename='scratch-root-burst-static-allprefix-budget-probe'
    if '--balanced' in sys.argv:
        spec_balanced=importlib.util.spec_from_file_location('balanced_readonly',ROOT/'scratch-root-balanced-burst-candidate.py')
        constructor=importlib.util.module_from_spec(spec_balanced)
        spec_balanced.loader.exec_module(constructor)
        basename='scratch-root-balanced-burst-static-allprefix-budget-probe'
    output=[]
    for H in range(8,21,2):
        n=1<<H;word,params=constructor.candidate(n)
        reachable=1;mask=(1<<n)-1;rows=[];prefix=0;cut_options=[]
        for index,q in enumerate(word):
            reach_bytes=reachable.to_bytes((n+7)//8,'little')
            def has(t):return (reach_bytes[t>>3]>>(t&7))&1
            holes=n-reachable.bit_count()
            reserve=n*holes//2
            cut_options.append((prefix+reserve,index,'ordinary-reserve',reserve))
            long_length,extra=divmod(n,q)
            short_holes=sum(not has(t*q) for t in range(1,long_length))
            long_holes=short_holes+(not has(long_length*q) if extra else 0)
            numerator=(q-extra)*long_length*short_holes+extra*(long_length+1)*long_holes
            half_cap=numerator//2
            intrinsic=(q-extra)*long_length*(long_length-1)//2+extra*(long_length+1)*long_length//2
            cap=min(half_cap,intrinsic)
            rows.append(dict(index=index,q=q,oldFittingHoles=holes,ordinaryReserve=reserve,
                             shortLength=long_length,longChainCount=extra,
                             shortQuotientHoles=short_holes,longQuotientHoles=long_holes,
                             halfHoleUpper=half_cap,intrinsicUpper=intrinsic,chosenUpper=cap,
                             prefixUpperBefore=prefix))
            prefix+=cap
            step=q
            while step<n:
                reachable=(reachable|(reachable<<step))&mask
                step*=2
            assert (reachable>>q)&1
        assert reachable==mask
        cut_options.append((prefix,len(word),'all-stage',0))
        # Include §343 paid connector tails at each actual completed anchor.
        for b in range(1,H):
            m=1<<b;cut=word.index(m-1)+1
            base={q for j in range(1,b) for q in [1<<j,(1<<j)-1]}
            upper=2*sum(n*((1<<j)-1)//2 for j in range(1,b))
            for q in word[cut:]:
                if q in base:continue
                s=1<<q.bit_length();L=((s-1)*(s-2)-1)//q
                upper+=n*L//2
            old_fee=sum(row['chosenUpper'] for row in rows[:cut])
            cut_options.append((old_fee+upper,cut,'dyadic-tail',upper))
        best=min(cut_options)
        scans=sum(n-q for q in word)
        result=dict(H=H,n=n,word=word,parameters=params,scans=scans,
                    allStageUpper=prefix,allStageToScans=str(F(prefix,scans)),
                    bestHybridUpper=best[0],bestHybridToScans=str(F(best[0],scans)),
                    bestCut=best[1],bestTailType=best[2],bestTailUpper=best[3],rows=rows,
                    scope='Finite all-input upper certificates only; not actual worst cost or asymptotic certificate lower.')
        output.append(result)
        (ROOT/(basename+'.json')).write_text(
            json.dumps(output,indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in result.items() if k not in ['word','parameters','rows']}),flush=True)


if __name__=='__main__':main()
