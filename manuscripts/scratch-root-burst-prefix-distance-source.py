"""Full-prefix-fixed shortest-path affine sources for the burst word.

Every retained gap is included in directed distance constraints. Resulting
integer raw keys are bijective, not independent binary threshold ideals.
"""
from pathlib import Path
from fractions import Fraction
import heapq
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('probe',ROOT/'scratch-root-burst-gap-periodic-probe.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def distances(d,gaps):
    edges={}
    for g in gaps:
        s=g%d
        if s:
            cost=(g-1)//d
            edges[s]=min(cost,edges.get(s,cost))
    D=[None]*d;D[0]=0;heap=[(0,0)]
    while heap:
        distance,a=heapq.heappop(heap)
        if D[a]!=distance:continue
        for s,cost in edges.items():
            b=(a-s)%d
            proposed=distance+cost
            if D[b] is None or proposed<D[b]:
                D[b]=proposed;heapq.heappush(heap,(proposed,b))
    assert None not in D
    return D,edges


def main():
    rows=[]
    for H in [64,128,256]:
        n=1<<H;Q,params=p.candidate_module.candidate(n)
        B=Fraction(sum(n-q for q in Q),n)
        for d in [32,128,512,2048]:
            chosen=None;tested=0
            for index,q in enumerate(Q):
                if q%d==0 or q<8*d or q>n//(256*(len(Q)+1)*d*d):continue
                D,edges=distances(d,Q[:index])
                total=sum(D);v=[d*x-total for x in D]
                V=max(map(abs,v))
                if 64*(len(Q)+1)*V>n:continue
                assert sum(v)==0 and len({(a+v[a])%d for a in range(d)})==d
                assert all(g+v[(a+g)%d]-v[a]>0 for g in Q[:index] for a in range(d))
                after,L,S=step(v,q);tested+=1
                density=Fraction(L,d)
                if chosen is None or L>chosen['targetMoves']:
                    chosen=dict(index=index,q=str(q),targetMoves=L,
                                targetMovesPerN=str(density),V=str(V),
                                targetToWholeScans=float(density/B),
                                edges=len(edges),sourceDistanceRange=max(D)-min(D))
            if chosen:
                row=dict(H=H,d=d,wordPasses=len(Q),testedTargets=tested,chosen=chosen)
                rows.append(row);print(json.dumps(row),flush=True)
    (ROOT/'scratch-root-burst-prefix-distance-source.json').write_text(
        json.dumps(dict(rows=rows,scope='Exact prefix-fixed distance-source target moves and finite margin; no all-input upper.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
