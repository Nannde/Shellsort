"""Independent retained-support additive/position/numeric band basis audit.

No frozen sources imported. Semigroup boolean DP, residue shortest paths,
literal position graph and actual insertion are independent references.
"""
from pathlib import Path
from itertools import permutations,combinations
from heapq import heappush,heappop
import json


def closure(N,G):
    yes=[False]*N;yes[0]=True
    for k in range(1,N):yes[k]=any(k>=g and yes[k-g] for g in G)
    return yes


def apery(q,G):
    dist=[None]*q;dist[0]=0;heap=[(0,0)]
    while heap:
        d,r=heappop(heap)
        if dist[r]!=d:continue
        for g in G:
            s=(r+g)%q;nd=d+g
            if dist[s] is None or nd<dist[s]:dist[s]=nd;heappush(heap,(nd,s))
    return dist


def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))


def step(x,g):
    y=list(x);W=C=0
    for i in range(g,len(x)):
        key=y[i];j=i
        while j>=g:
            C+=1
            if y[j-g]<key:break
            y[j]=y[j-g];j-=g;W+=1
        y[j]=key
    return y,W,C


def fixedpoint(N,G,missing):
    adj=[set() for _ in range(N)];degree=[0]*N
    for g in G:
        for i in range(N-g):adj[i].add(i+g)
    # Independent forward reachability before adding reversed witness edge.
    reached={0};todo=[0]
    while todo:
        u=todo.pop()
        for v in adj[u]:
            if v not in reached:reached.add(v);todo.append(v)
    assert missing not in reached
    adj[missing].add(0)
    for row in adj:
        for v in row:degree[v]+=1
    heap=[]
    for v,d in enumerate(degree):
        if d==0:heappush(heap,v)
    order=[]
    while heap:
        u=heappop(heap);order.append(u)
        for v in adj[u]:
            degree[v]-=1
            if degree[v]==0:heappush(heap,v)
    assert len(order)==N;x=[0]*N
    for a,v in enumerate(order):x[v]=a
    assert x[0]>x[missing] and all(held(x,g) for g in G)
    return x


def main():
    cases=aperychecks=witnesses=zero=0
    for H in range(2,17):
        for q in range(2,H+1):
            supports=[(q,),tuple(sorted({q,q+1})),tuple(sorted({q,2*q})),tuple(sorted({q,q+2,2*q+1}))]
            for G in supports:
                for N in [2*H,4*H]:
                    yes=closure(N,G);w=apery(q,G)
                    B=[d for d in range(H,H+q) if not yes[d]]
                    fromresidue=[]
                    for r in range(q):
                        e=H+(r-H)%q
                        if w[r] is None or e<w[r]:fromresidue.append(e)
                    assert sorted(fromresidue)==B;aperychecks+=q
                    extended=closure(N,list(G)+B)
                    assert all(extended[d] for d in range(H,2*H))
                    for b in B:
                        # ALL other band gaps, not merely the chosen basis,
                        # are allowed; missing b must still be impossible.
                        allheld=sorted(set(G)|set(range(2*H,N))|(set(range(H,2*H))-{b}))
                        assert not closure(N,allheld)[b]
                        x=fixedpoint(N,allheld,b)
                        for g in allheld:
                            y,fee,_=step(x,g);assert y==x and fee==0;zero+=1
                        witnesses+=1
                    cases+=1
    completeinputs=words=exactscan=0
    for H in range(2,5):
        for G in [(2,),(3,),(2,3),(3,4),(4,5)]:
            if min(G)>H:continue
            N=2*H;q=min(G);yes=closure(N,G)
            B=[d for d in range(H,H+q) if not yes[d]]
            for x in permutations(range(N)):
                if not all(held(x,g) for g in G if g<N):continue
                completeinputs+=1
                for word in permutations(B):
                    y=list(x);W=C=0
                    for b in word:y,f,c=step(y,b);W+=f;C+=c
                    assert all(held(y,g) for g in range(H,2*H))
                    assert C==sum(N-b for b in B) and W<=C
                    words+=1;exactscan+=1
    consecutive=0;rows=[]
    for q in range(2,81):
        w=apery(q,[q,q+1]);assert w==[r*(q+1) for r in range(q)]
        for t in range(1,q+3):
            H=t*q;yes=closure(2*H,[q,q+1])
            B=[d for d in range(H,H+q) if not yes[d]]
            assert B==[H+r for r in range(t+1,q)] and len(B)==max(q-1-t,0)
            consecutive+=1
        if q in [4,8,16]:
            rows.append(dict(q=q,exampleCounts=[dict(t=t,required=max(q-1-t,0)) for t in [1,q//2,q-1]]))
    audit=dict(scope='Exact generic retained-semigroup macro closure basis and paid comparison scan/upper bounds',
               leanVerified=False,retainedSupportBandParameterCases=cases,
               independentAperyWindowResidueChecks=aperychecks,
               ordinaryOmittedWindowHoleWitnesses=witnesses,
               actualZeroMoveHeldPassChecks=zero,
               completeSmallRetainedEntryInputs=completeinputs,
               completeMinimalBasisWordHistories=words,
               exactTwoElementScanChecks=exactscan,
               consecutiveRetainedParameterChecks=consecutive,consecutiveExamples=rows,
               allSizeBasis='[H,H+q) minus retained positive additive semigroup, q=min positive retained gap<=H',
               paidScan='sum_required_b (N-b); exact total comparisons for N=2H',
               boundary='Obtaining retained orders and arbitrary non-band-closing schedules remain outside this method obligation; main/secondary OPEN')
    Path('scratch-root-retained-semigroup-band-apery-basis-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
