"""Exact cone ceilings versus complete normalized integer enumeration."""
from pathlib import Path
import itertools
import json
import math
import random
import heapq

ROOT=Path(__file__).resolve().parent
def distances(d,G):
    edges={}
    for g in G:
        if g%d:edges[g%d]=min((g-1)//d,edges.get(g%d,(g-1)//d))
    D=[None]*d;D[0]=0;heap=[(0,0)]
    while heap:
        distance,a=heapq.heappop(heap)
        if D[a]!=distance:continue
        for s,cost in edges.items():
            b=(a-s)%d;proposed=distance+cost
            if D[b] is None or proposed<D[b]:
                D[b]=proposed;heapq.heappush(heap,(proposed,b))
    return D,edges


def main():
    rng=random.Random(20261011334)
    states=graphs=pairchecks=finite=0
    for d in range(2,6):
        for _ in range(12):
            G=sorted(set([d+1]+[rng.randrange(1,3*d+1) for k in range(3)]))
            D,edges=distances(d,G)
            infinity=1000000
            floyd=[[0 if a==b else infinity for b in range(d)] for a in range(d)]
            for a in range(d):
                for g in G:
                    b=(a+g)%d
                    floyd[a][b]=min(floyd[a][b],(g-1)//d)
            for k in range(d):
                for a in range(d):
                    for b in range(d):floyd[a][b]=min(floyd[a][b],floyd[a][k]+floyd[k][b])
            assert D==[floyd[a][0] for a in range(d)]
            ceilings=[[-infinity]*d for _ in range(d)]
            ranges=[range(-floyd[0][a],floyd[a][0]+1) for a in range(1,d)]
            for tail in itertools.product(*ranges):
                F=(0,)+tail
                if not all(F[a]-F[(a+g)%d]<=(g-1)//d for g in G for a in range(d)):continue
                v=[d*a-sum(F) for a in F]
                assert sum(v)==0 and len({(a+v[a])%d for a in range(d)})==d
                assert all(g+v[(a+g)%d]-v[a]>0 for g in G for a in range(d))
                for a in range(d):
                    for b in range(d):ceilings[a][b]=max(ceilings[a][b],F[a]-F[b])
                states+=1
            assert ceilings==floyd
            for b in range(d):
                F=[floyd[a][b] for a in range(d)]
                assert F[b]==0
                v=[d*a-sum(F) for a in F]
                V=max(map(abs,v));n=max(128,16*(V+max(G)+d))
                x=[i+v[i%d] for i in range(n)]
                for g in G:
                    assert all(x[i]<x[i+g] for i in range(n-g))
                    before=x[:];W=0
                    for i in range(g,n):
                        value,j=x[i],i
                        while j>=g and x[j-g]>value:
                            x[j]=x[j-g];j-=g;W+=1
                        x[j]=value
                    assert W==0 and x==before
                finite+=1
            pairchecks+=d*d;graphs+=1
    tentchecks=0
    for d in [4,8,16,32,64,128]:
        h=[min(a,d-1-a) for a in range(d)]
        for s in range(d):
            assert max(h[a]-h[(a+s)%d] for a in range(d))==min(s,d-s,d//2-1)
            tentchecks+=1
    result=dict(completeConeGraphs=graphs,completeNormalizedIntegerStates=states,
                exactPairCeilings=pairchecks,finiteLiteralPrefixNoopSources=finite,
                exactTentPhaseDropChecks=tentchecks,
                scope='Exact restricted residue-shift class; not all-input complexity.')
    (ROOT/'scratch-root-prefix-distance-affine-cone-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
