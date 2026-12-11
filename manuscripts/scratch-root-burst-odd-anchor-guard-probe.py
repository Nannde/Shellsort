"""Full-prefix sources at the candidate's actual dyadic/minus-one anchors.

Period d=m-1 (odd), retained d and d+1. Extra old gaps are exact cyclic
slack lower guards. Specific sources only, never an all-input upper.
"""
from fractions import Fraction as F
from pathlib import Path
import heapq
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def distances(d,word):
    edges={}
    for q in word:
        residue=q % d
        if residue:
            price=(q-1)//d
            edges[residue]=min(price,edges.get(residue,price))
    dist=[None]*d
    dist[0]=0
    todo=[(0,0)]
    while todo:
        price,a=heapq.heappop(todo)
        if price!=dist[a]:
            continue
        for residue,cost in edges.items():
            b=(a-residue) % d
            bound=price+cost
            if dist[b] is None or bound<dist[b]:
                dist[b]=bound
                heapq.heappush(todo,(bound,b))
    assert None not in dist
    return dist


def guards(a,word):
    d=len(a)
    sigma=[1+int(r==d-1)+a[r]-a[(r+1) % d] for r in range(d)]
    assert min(sigma)>=0 and sum(sigma)==d+1
    prefix=[0]
    for z in sigma+sigma:
        prefix.append(prefix[-1]+z)
    active=0
    for q in word:
        quotient,length=divmod(q,d)
        # Every rank-cut old-order inequality is equivalent to this arc guard.
        for r in range(d):
            arc=prefix[r+length]-prefix[r]
            assert arc>=length-quotient
            assert (a[(r+length) % d]<=a[r]+quotient+(r+length)//d)==(arc>=length-quotient)
        active+=length>quotient
    return sigma,active


def main():
    results=[]
    for H,m in [(64,128),(64,512),(128,512),(128,2048),(256,512),(256,2048)]:
        n=1<<H
        word,params=candidate.candidate(n)
        d=m-1
        index=word.index(d)+1
        earlier=word[:index]
        assert m in earlier and d in earlier
        D=distances(d,earlier)
        cases=[('outward',D),('inward',[-D[(-r) % d] for r in range(d)])]
        shift=d//2
        cases.append(('two-outward',[min(D[r],D[(r-shift) % d]+max(D)//8) for r in range(d)]))
        cases.append(('two-inward',[max(-D[(-r) % d],-D[(shift-r) % d]+max(D)//8) for r in range(d)]))
        scans=F(sum(n-q for q in word),n)
        rows=[]
        for name,values in cases:
            v=[d*z-sum(values) for z in values]
            cap=max(map(abs,v))
            assert 64*(len(word)+1)*cap<=n
            assert all(q+v[(r+q) % d]-v[r]>0 for q in earlier for r in range(d))
            a=[max(values)-z for z in values]
            sigma,active=guards(a,earlier)
            costs=[]
            out=v[:]
            for q in word:
                out,w,energy=step(out,q)
                costs.append(w)
            assert all(w==0 for w in costs[:index]) and out==[0]*d
            density=F(sum(costs),d)
            row=dict(name=name,sourceF=list(map(str,values)),sourceCap=str(cap),
                     normalizedCounts=list(map(str,a)),slack=list(map(str,sigma)),
                     activeEarlierArcGuards=active,periodicMovesPerN=str(density),
                     moveScanRatio=float(density/scans),perPassMoves=list(map(str,costs)))
            rows.append(row)
        result=dict(H=H,m=m,d=d,prefixLength=index,wordPasses=len(word),
                    gaps=list(map(str,word)),rows=rows,scansPerN=str(scans),
                    scope='Specific honest full-prefix sources at actual anchors; no all-input upper.')
        results.append(result)
        (ROOT/'scratch-root-burst-odd-anchor-guard-probe.json').write_text(
            json.dumps(results,indent=2),encoding='utf-8')
        print(json.dumps(dict(H=H,m=m,d=d,prefixLength=index,
                              activeGuards=rows[0]['activeEarlierArcGuards'],
                              ratios=[r['moveScanRatio'] for r in rows])),flush=True)


if __name__=='__main__':main()
