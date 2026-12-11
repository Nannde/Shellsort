"""NEW464 driver: writes NEW audit, freeze after registration.

Paid q acquisition and universal closure are checked on original arrays.
The lower uses ONE reverse-block input for all q and all band suffixes.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
from random import Random
import heapq,json
from scratch_root_paid_single_connector_band import (
    reverse_rank_blocks,paid_connector_package,square_root_connector_package,
    complete_stage_architecture_example,no_small_connector_scan_lower)

counts=Counter();rng=Random(464)
def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<=key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C
def held(x,g):return all(x[i]<x[i+g]for i in range(len(x)-g))
def span(x,H):return all(held(x,g)for g in range(2*H,len(x)))
def witness(N,H,q,missing):
    gaps={q,H}|(set(range(H,N))-{missing})
    graph=[set()for _ in range(N)];deg=[0]*N
    for g in gaps:
        for i in range(N-g):graph[i].add(i+g)
    graph[missing].add(0)
    for row in graph:
        for j in row:deg[j]+=1
    ready=[i for i in range(N)if deg[i]==0];heapq.heapify(ready);order=[]
    while ready:
        i=heapq.heappop(ready);order.append(i)
        for j in graph[i]:
            deg[j]-=1
            if deg[j]==0:heapq.heappush(ready,j)
    assert len(order)==N
    x=[0]*N
    for rank,i in enumerate(order):x[i]=rank
    return tuple(x)

# All tiny actual entrance states, then actual q+ascending basis history.
for N in range(4,9):
    perms=tuple(permutations(range(N)))
    for H in range(2,N//2+1):
        entries=[x for x in perms if held(x,H)and span(x,H)]
        for q in range(1,H+1):
            pkg=paid_connector_package(N,H,q);images=set()
            for x in entries:
                a,w,c=insertion(x,q);images.add(a)
                assert w<=pkg['connectorMoveUpper']and c<=pkg['connectorComparisonUpper']
                assert held(a,H)and held(a,q)and span(a,H)
                W=w;C=c
                for e in pkg['basis']:
                    a,u,v=insertion(a,e);W+=u;C+=v
                    counts['literalPaidPackagePasses']+=1
                assert W<=pkg['allEntryMoveUpper']and C<=pkg['allEntryComparisonUpper']
                assert all(held(a,g)for g in range(H,2*H))
                counts['allTinyActualAcquisitionAndClosureHistories']+=1
            if N<=7:
                expected={x for x in perms if held(x,H)and held(x,q)and span(x,H)}
                assert images==expected
                counts['independentExactPostQImageEqualities']+=1

# Omitted primitive witnesses survive the q pass and EVERY other band gap.
for H in range(2,11):
    for N in(2*H,2*H+1,4*H+3):
        for q in range(1,H+1):
            pkg=paid_connector_package(N,H,q)
            for b in pkg['basis']:
                x=witness(N,H,q,b);assert held(x,H)and held(x,q)and span(x,H)and x[0]>x[b]
                a,w,c=insertion(x,q);assert a==x and w==0 and c==N-q
                for g in range(H,2*H):
                    if g==b:continue
                    a,w,c=insertion(a,g);assert a==x and w==0 and c==N-g
                    counts['omittedBasisActuallyExecutedZeroPasses']+=1
                counts['ordinaryOmittedPrimitiveSurvivesAcquisitionWitnesses']+=1
                interleaved=list(range(H,N));interleaved.remove(b);interleaved+=[q,q]
                rng.shuffle(interleaved);a=x
                for g in interleaved:
                    a,w,_=insertion(a,g);assert a==x and w==0
                counts['omittedPrimitiveArbitraryInterleavingFixedPoints']+=1

# ONE input per N/H, reused for ALL q, arbitrary band orders/repetitions.
for H in range(2,35):
    for N in(2*H,2*H+1,3*H+2,5*H+1):
        x=reverse_rank_blocks(N,H)['input'];assert all(held(x,g)for g in range(H,N))
        for q in range(1,H+1):
            pkg=paid_connector_package(N,H,q);a,w,c=insertion(x,q)
            assert w==pkg['sameSourceAcquisitionMoves']and c==pkg['sameSourceAcquisitionComparisons']==w+N-H
            assert all(held(a,g)for g in range(H,N))
            if q<H and w:assert c<w+N-q
            Q=list(pkg['basis']);rng.shuffle(Q)
            Q+=rng.choices(range(H,2*H),k=3)
            before=a;total=c
            for g in Q:
                a,u,v=insertion(a,g);assert a==before and u==0 and v==N-g
                total+=v;counts['sameSourceSuffixActualFixedPasses']+=1
            assert total>=pkg['everyUniversalSuffixSameSourceComparisonLower']>=pkg['uniformTradeoffLower']
            counts['sameInputAllConnectorExactCostSignatures']+=1
            interleaved=Q+[q,q]+rng.choices(range(H,N),k=3);rng.shuffle(interleaved)
            a=x;C=0
            for g in interleaved:a,u,v=insertion(a,g);C+=v
            assert C>=pkg['everyUniversalSuffixSameSourceComparisonLower']
            assert all(held(a,g)for g in range(H,2*H))
            counts['sameSourceNonmonotoneAcquisitionInterleavings']+=1
        r=no_small_connector_scan_lower(N,H)
        assert r['mandatoryScan']==paid_connector_package(N,H,H)['mandatoryBasisScan']
        counts['zeroSmallConnectorScanBarriers']+=1
        prefix=x
        for g in range(N-1,H-1,-1):
            a,w,c=insertion(prefix,g);assert a==x and w==0 and c==N-g
            counts['aboveOnlyPrefixActuallyPaidFixedPasses']+=1;counts['aboveOnlyPrefixComparisons']+=c

# Uniform scalar inequalities, all q including coprime/nondivisor cases.
for H in range(2,141):
    for N in(2*H,2*H+1,3*H,7*H+2):
        for q in range(1,H+1):
            p=paid_connector_package(N,H,q)
            assert p['mandatoryBasisScan']+N-q>=F(N*q,16)
            assert p['sameSourceAcquisitionComparisons']>=F(N*H,8*q)
            assert p['uniformTradeoffLower']**2>=F(N*N*H,256)
            assert p['allEntryComparisonUpper']<=N*(1+F(H,q)+4*q)
            counts['allQAllNExactTradeoffInequalities']+=1
        p=square_root_connector_package(N,H)
        assert p['allEntryComparisonUpper']**2<=49*N*N*H
        counts['integerRootNoDivisibilityOptimisations']+=1

# Actual COMPLETE sorting words at top H=floor(N/2), all scans/Pratt tail paid.
for N in range(4,9):
    report=complete_stage_architecture_example(N);word=report['word']
    for x in permutations(range(N)):
        a=x;C=0
        for g in word:a,w,c=insertion(a,g);C+=c
        assert a==tuple(range(N))and C<=report['allInputComparisonUpper']
        counts['independentAllTinyCompleteSortingWords']+=1
for N in range(9,81):
    report=complete_stage_architecture_example(N);H=report['H'];p=report['package']
    for trial in range(4):
        x=list(range(N));rng.shuffle(x);a=tuple(x);C=0
        for g in report['word']:a,w,c=insertion(a,g);C+=c
        assert a==tuple(range(N))and C<=report['allInputComparisonUpper']
        counts['allLengthNonmultipleCompleteSortingExamples']+=1
    x=reverse_rank_blocks(N,H)['input'];a,w,c=insertion(x,H);assert a==x and w==0
    # The mandatory stage comparison lower already holds before ANY later tail.
    C=c
    for g in p['word']:a,w,c=insertion(a,g);C+=c
    assert C>=p['uniformTradeoffLower'];counts['sameSourceTopStageWholePrefixLowerChecks']+=1

for r in(reverse_rank_blocks(10,4,max_sites=1),paid_connector_package(20,8,3,max_span=1),complete_stage_architecture_example(20,max_passes=1)):
    assert r['status']=='UNKNOWN'and not any(k in r for k in('word','input','allEntryComparisonUpper'))
counts['unknownWithoutWordPriceOrInputChecks']=3
out=dict(section=464,counts=dict(counts),comparisonArchitectureOrder='Theta(N sqrt(H)) over ALL universally band-closing words with at most ONE distinct gap below H, arbitrary legal larger gaps/order/repetitions, initial actual H/span class',
         perWordSameSourceLower='C(w;R_NH)>=N(q+H/q)/32 >=N sqrt(H)/16, independent of where q first occurs',
         chosenIntegerRootUpper='q=floor sqrt(H), C<=7N sqrt(H), including actual acquisition',
         fullScheduleScope='At top H=floor(N/2), the optimum worst-comparison order in this staged architecture is Theta(N^(3/2)); every later suffix retains the lower, and explicit Pratt completion attains the upper. Not all Shellsort schedules.',
         moveOnlyLower='NOT PROVED; comparison lower pays unavoidable scans',notLeanVerified=True)
Path('scratch-root-paid-single-connector-band-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out))
