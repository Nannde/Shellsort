"""Whole-word cone sources, including inward and outward distance envelopes.

Finite periodic lower evidence only. All sources satisfy the entire real
prefix and execute the original word without reset. The fixed affine pass
module is imported read-only. No registered bytes are changed.
"""
from fractions import Fraction as F
from pathlib import Path
import heapq
import importlib.util
import json
import random
from time import perf_counter
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def distances(d, gaps):
    edges={}
    for q in gaps:
        residue=q % d
        if residue:
            cost=(q-1)//d
            edges[residue]=min(cost,edges.get(residue,cost))
    values=[None]*d
    values[0]=0
    todo=[(0,0)]
    while todo:
        cost,a=heapq.heappop(todo)
        if values[a]!=cost:
            continue
        for residue,weight in edges.items():
            b=(a-residue) % d
            bound=cost+weight
            if values[b] is None or bound<values[b]:
                values[b]=bound
                heapq.heappush(todo,(bound,b))
    assert None not in values
    return values


def wholeword(v, word):
    source=v[:]
    costs=[]
    for q in word:
        v,w,energy=step(v,q)
        costs.append(w)
    assert v==[0]*len(v)
    return sum(costs),costs


def main():
    rng=random.Random(20261014340)
    outputs=[]
    configs=[(64,15,256),(128,80,512),(256,169,512),(128,64,1024)]
    for H,exponent,d in configs:
        started=perf_counter()
        n=1<<H
        word,params=candidate.candidate(n)
        target=(1<<exponent)-1
        index=word.index(target)
        D=distances(d,word[:index])
        span=max(D)
        scans=F(sum(n-q for q in word),n)
        probes=[]
        seeds=[('outward',D),('inward',[-D[(-a) % d] for a in range(d)])]
        for kind in ['outward-min','inward-max','mean']:
            for count in [2,4,8,16]:
                roots=rng.sample(range(d),count)
                offsets=[rng.randrange(max(1,span//(count+1))) for _ in roots]
                outward=[[D[(a-root) % d]+offset for a in range(d)] for root,offset in zip(roots,offsets)]
                inward=[[-D[(root-a) % d]+offset for a in range(d)] for root,offset in zip(roots,offsets)]
                if kind=='outward-min':
                    values=[min(row[a] for row in outward) for a in range(d)]
                elif kind=='inward-max':
                    values=[max(row[a] for row in inward) for a in range(d)]
                else:
                    components=outward[:count//2]+inward[count//2:]
                    values=[sum(row[a] for row in components)//count for a in range(d)]
                seeds.append((f'{kind}-{count}',values))
        for name,values in seeds:
            total=sum(values)
            v=[d*a-total for a in values]
            cap=max(map(abs,v))
            assert 64*(len(word)+1)*cap<=n
            assert sum(v)==0 and len({(a+v[a]) % d for a in range(d)})==d
            assert all(q+v[(a+q) % d]-v[a]>0 for q in word[:index] for a in range(d))
            moves,costs=wholeword(v,word)
            assert all(w==0 for w in costs[:index])
            density=F(moves,d)
            probe=dict(name=name,sourceF=list(map(str,values)),sourceCap=str(cap),
                       periodicMovesPerN=str(density),movesToScans=float(density/scans),
                       perPassMoves=list(map(str,costs)))
            probes.append(probe)
        best=max(probes,key=lambda r:F(r['periodicMovesPerN']))
        output=dict(H=H,exponent=exponent,d=d,targetIndex=index,wordPasses=len(word),
                    gaps=list(map(str,word)),scansPerN=str(scans),probes=probes,
                    bestName=best['name'],bestMoveScanRatio=best['movesToScans'],
                    elapsedSeconds=round(perf_counter()-started,3),
                    scope='Specific exact periodic source orbits with protected finite lower margins; no upper.')
        outputs.append(output)
        (ROOT/'scratch-root-burst-prefix-envelope-wholeword-search.json').write_text(
            json.dumps(outputs,indent=2),encoding='utf-8')
        print(json.dumps({key:value for key,value in output.items() if key not in ['gaps','probes','scansPerN']}),flush=True)


if __name__=='__main__':main()
