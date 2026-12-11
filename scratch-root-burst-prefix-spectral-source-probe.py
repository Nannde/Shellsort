"""Integer spectral seeds obey the whole actual earlier prefix exactly.

Trigonometric floats propose integer patterns only; all legality and costs
are subsequently exact integer arithmetic. Not a spectral bound or theorem.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import math
from time import perf_counter
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def max_scale(pattern,old,d):
    bounds=[]
    for q in old:
        increment=max(pattern[r]-pattern[(r+q)%d] for r in range(d))
        if increment>0:
            bounds.append(((q-1)//(d*increment),q,increment))
    assert bounds
    return min(bounds)


def main():
    results=[]
    for H,b,d in [(64,36,512),(128,72,512),(256,144,1024)]:
        started=perf_counter();n=1<<H
        word,params=candidate.candidate(n)
        target=(1<<b)-1;cut=word.index(target)+1;old=word[:cut]
        safe=n//(64*(len(word)+1))
        proposals=[]
        for frequency in range(1,d//2+1):
            pattern=[round(1024*math.cos(2*math.pi*frequency*r/d+math.pi/7)) for r in range(d)]
            if len(set(pattern))==1:
                continue
            A,q,inc=max_scale(pattern,old,d)
            if not A:
                continue
            v=[d*A*a-A*sum(pattern) for a in pattern]
            cap=max(map(abs,v))
            if cap>safe:
                A=A*safe//cap
                if not A:
                    continue
                v=[d*A*a-A*sum(pattern) for a in pattern]
                cap=max(map(abs,v))
            proposals.append(dict(frequency=frequency,pattern=pattern,A=A,
                                  cap=cap,tightGap=q,tightPatternDrop=inc,window=v))
        assert proposals
        selected=sorted(proposals,key=lambda p:p['cap'],reverse=True)[:8]
        # Include first harmonic as an independently interpretable seed.
        first=next(p for p in proposals if p['frequency']==1)
        if first not in selected:selected.append(first)
        rows=[];scans=F(sum(n-q for q in word),n)
        for p in selected:
            v=p['window'][:]
            assert sum(v)==0 and len({(r+v[r])%d for r in range(d)})==d
            assert all(q+v[(r+q)%d]-v[r]>0 for q in old for r in range(d))
            assert 64*(len(word)+1)*p['cap']<=n
            costs=[];spans=[]
            for q in word:
                v,w,a=step(v,q)
                costs.append(w);spans.append(a)
            assert v==[0]*d and all(w==0 for w in costs[:cut])
            assert sum(2*q*a for q,a in zip(word,spans))==sum(a*a for a in p['window'])
            density=F(sum(costs),d)
            row=dict(frequency=p['frequency'],integerPattern=p['pattern'],scale=str(p['A']),
                     sourceCap=str(p['cap']),tightGap=str(p['tightGap']),
                     periodicMovesPerN=str(density),moveScanRatio=float(density/scans),
                     activePasses=sum(bool(w) for w in costs),
                     perPassMoves=list(map(str,costs)))
            rows.append(row)
        result=dict(H=H,b=b,d=d,prefixLength=cut,word=list(map(str,word)),
                    parameters=params,proposalCount=len(proposals),rows=rows,seconds=round(perf_counter()-started,3),
                    scope='Specific integer full-prefix-fixed spectral sources, no all-input upper or candidate rejection.')
        results.append(result)
        (ROOT/'scratch-root-burst-prefix-spectral-source-probe.json').write_text(
            json.dumps(results,indent=2),encoding='utf-8')
        best=max(rows,key=lambda row:F(row['periodicMovesPerN']))
        print(json.dumps(dict(H=H,b=b,d=d,proposalCount=len(proposals),tested=len(rows),
                             bestFrequency=best['frequency'],bestMovesPerN=best['periodicMovesPerN'],
                             bestRatio=best['moveScanRatio'],seconds=result['seconds'])),flush=True)


if __name__=='__main__':main()
