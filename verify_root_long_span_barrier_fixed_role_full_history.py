"""Independent literal long-span/full-chain/fixed-role band audit.

No old harmonic/kernel/verifier imports. All comparisons/moves real.
"""
from pathlib import Path
from itertools import permutations,product
from fractions import Fraction
import random
import json


def H(n):return sum((Fraction(1,k) for k in range(1,n+1)),Fraction(0))


def inverse_edges(x,m):
    N=len(x)
    return {(r,s) for r in range(N) for s in range(r+m,min(N,r+2*m)) if x[r]>x[s]}


def span_ok(x,m):
    return all(x[r]<x[s] for r in range(len(x)) for s in range(r+2*m,len(x)))


def entry_graph(x,m):
    E=inverse_edges(x,m)
    L={r for r,s in E};R={s for r,s in E}
    assert not L&R
    degreesL={r:sum(u==r for u,v in E) for r in L}
    degreesR={s:sum(v==s for u,v in E) for s in R}
    assert all(v<=m for v in list(degreesL.values())+list(degreesR.values()))
    return E,L,R,min(sum((H(v) for v in degreesL.values()),Fraction(0)),
                     sum((H(v) for v in degreesR.values()),Fraction(0)))


def pass_step(x,g,m,original_edges,counters):
    a=list(x);W=C=0
    matched={(r,r+g) for r in range(len(x)-g) if x[r]>x[r+g]}
    vertices=[v for edge in matched for v in edge]
    assert len(vertices)==len(set(vertices))
    predicted=list(x)
    for r,s in matched:predicted[r],predicted[s]=x[s],x[r]
    for i in range(g,len(a)):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            before=inverse_edges(a,m)
            assert (j-g,j) in original_edges
            a[j-g],a[j]=a[j],a[j-g];j-=g;W+=1
            assert span_ok(a,m) and inverse_edges(a,m)<=before
            counters['microsteps']+=1
    assert a==predicted and W==len(matched)
    assert inverse_edges(a,m)<=original_edges and C>=len(a)-g
    counters['matchingPasses']+=1
    return a,W,C


def bands(N):
    out=[];m=1
    while m<N:out.append((m,list(range(m,min(2*m,N)))));m*=2
    return out[::-1]


def run_full(x,orders,counters):
    cur=list(x);W=C=0
    for m,order in orders:
        assert span_ok(cur,m)
        E,L,R,bound=entry_graph(cur,m)
        sourcevalues={r:cur[r] for r in L};sinkvalues={r:cur[r] for r in R}
        for g in order:
            cur,w,c=pass_step(cur,g,m,E,counters);W+=w;C+=c
            assert all(cur[r]<=sourcevalues[r] for r in L)
            assert all(cur[r]>=sinkvalues[r] for r in R)
            sourcevalues={r:cur[r] for r in L};sinkvalues={r:cur[r] for r in R}
    assert cur==list(range(len(x)))
    return W,C


def main():
    counters={'microsteps':0,'matchingPasses':0}
    entries=bandorders=meanchecks=fullinputs=fullorders=0
    for N in range(2,8):
        for m in [1,2,4]:
            if m>=N:continue
            gaps=list(range(m,min(2*m,N)))
            for x in permutations(range(N)):
                if not span_ok(x,m):continue
                E,L,R,bound=entry_graph(x,m);entries+=1
                total=count=0
                for order in permutations(gaps):
                    cur=list(x);W=0
                    for g in order:
                        cur,w,c=pass_step(cur,g,m,E,counters);W+=w
                    total+=W;count+=1;bandorders+=1
                assert Fraction(total,count)<=bound<=Fraction(N//2)*H(m)
                meanchecks+=1

    rows=[]
    for N in range(2,8):
        bs=bands(N);orders=list(product(*(list(permutations(g)) for m,g in bs)))
        bound=Fraction(N//2)*sum((H(m) for m,g in bs),Fraction(0));maxmean=Fraction(0)
        witness=None
        for x in permutations(range(N)):
            total=0
            for choices in orders:
                W,C=run_full(x,[(bs[k][0],choices[k]) for k in range(len(bs))],counters)
                total+=W;fullorders+=1
                assert C>=N*(N-1)//2
            mean=Fraction(total,len(orders));assert mean<=bound
            if mean>maxmean:maxmean=mean;witness=list(x)
            fullinputs+=1
        rows.append(dict(N=N,bandOrders=len(orders),exactMaxInputWordExpectation=str(maxmean),
                         harmonicWholeWordUpper=str(bound),oneWorstExpectedInput=witness,
                         scope='ALL input permutations and ALL random-band orders at this bounded N'))

    rng=random.Random(387061);samples=moves=comparisons=passes=0
    for trial in range(64):
        N=rng.randrange(8,65);x=list(range(N));rng.shuffle(x);orders=[]
        for m,gaps in bands(N):
            rng.shuffle(gaps);orders.append((m,gaps))
        W,C=run_full(x,orders,counters)
        moves+=W;comparisons+=C;passes+=N-1;samples+=1
        # Individual cost can exceed the expectation bound; no such sample
        # comparison is used to prove the analytic expectation theorem.
    audit=dict(scope='Long-span barrier exactly reduces ALL actual band entries to a '
                     'fixed-role proper-colored bipartite graph; ALL-input WORD expectation only.',
               leanVerified=False,completeLongSpanEntryInputs=entries,
               allBandOrderHistories=bandorders,exactHarmonicBandExpectationChecks=meanchecks,
               completeFullWordInputPermutations=fullinputs,completeFullWordHistories=fullorders,
               exactMatchingPassChecks=counters['matchingPasses'],
               actualMicrostepSpanAndEdgeChecks=counters['microsteps'],
               sampledGeneralInputWholeHistories=samples,sampledActualPasses=passes,
               sampledActualMoves=moves,sampledActualComparisons=comparisons,rows=rows)
    Path('scratch-root-long-span-barrier-fixed-role-full-history-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
