"""NEW463 driver; writes NEW audit only. Freeze after registration.

Literal original-N insertion verifies weighted adjacent/far packing,
ascending basis cost, full random-word Green envelopes and risk.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from math import factorial
from collections import Counter
from random import Random
import json
from scratch_root_weighted_apery_window_budget import (
    weighted_basis_data,actual_weighted_window_model,thin_last_hole_profile)
from scratch_root_full_history_residue_window_budget import (
    actual_full_history_window_conditional_budget)

counts=Counter();rng=Random(463)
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
def held(x,g):return all(x[i]<x[i+g]for i in range(max(0,len(x)-g)))
def span(x,H):return all(x[i]<x[j]for i in range(len(x))for j in range(i+2*H,len(x)))
def packing(x,H,D):
    N=len(x);M=H*((N+H-1)//H);a=x+tuple(range(N,M));cells=M//H
    for b in range(cells-2):
        inv=[(i,j)for i in range(b*H,(b+1)*H)for j in range((b+2)*H,(b+3)*H)if a[i]>a[j]]
        L={i for i,j in inv};R={j for i,j in inv}
        assert all(2*H-D<=j-i<2*H for i,j in inv)
        assert len(L)<=D and len(R)<=D
        counts['literalFarAnchorEndpointPackingChecks']+=1

def check_entry(x,H,G,*,allwords=False,conditional=False):
    N=len(x);d=weighted_basis_data(N,H,G);q=d['q'];B=d['basis'];T=d['primitiveWeight'];D=d['maximumDeficit']
    assert all(held(x,g)for g in G)and span(x,H)
    model=actual_weighted_window_model(x,H,G,max_sites=256,max_blocks=100000)
    assert model['status']=='exact_actual_band_model'
    assert model['entryEnergy']<=model['weightedGreenUpper']<=2*d['ascendingBasisMoveUpper']
    packing(x,H,D)
    # ACTUAL ascending whole basis, paying the same original-array history.
    a=x;W=C=0
    for e in B:
        assert all(held(a,g)for g in range(H,e))
        packing(a,H,2*H-e)
        a,w,c=insertion(a,e);W+=w;C+=c
        assert w<=(2*d['cells']-3)*(2*H-e)
        assert all(held(a,g)for g in G)and span(a,H)
        counts['actualAscendingBasisPassPackingChecks']+=1
    assert W<=d['ascendingBasisMoveUpper']and C<=d['ascendingBasisComparisonUpper']<=4*d['mandatoryBasisScan']
    assert all(held(a,g)for g in range(H,2*H))
    if N==2*H:assert C==d['mandatoryBasisScan']
    counts['actualCompleteAscendingBasisHistories']+=1
    if allwords:orders=tuple(permutations(range(H,2*H)))
    else:
        rows=[]
        for _ in range(3):
            order=list(range(H,2*H));rng.shuffle(order);rows.append(tuple(order))
        orders=tuple(rows)
    total=F(0);totalMoment=F(0);tau=d['ascendingBasisMoveUpper'];z=F(12*tau+1,12*tau)if tau else F(1)
    for order in orders:
        a=x;wtotal=ctotal=0;remaining=set(range(H,2*H))
        for step,g in enumerate(order):
            if conditional and step<2:
                r=actual_full_history_window_conditional_budget(model,a+tuple(range(N,model['paddedN'])),sorted(remaining))
                assert r['status']=='exact_actual_global_conditional_window_budget'
                counts['oneGlobalRemainingColorGreenChecks']+=1
            a,w,c=insertion(a,g);wtotal+=w;ctotal+=c;remaining.remove(g)
            assert w<=min(N//2,(2*d['cells']-3)*D)
            assert all(held(a,g0)for g0 in G)and span(a,H)
            counts['literalWholeBandPassesAndRetainedPrefixes']+=1
        assert ctotal<=wtotal+d['fullBandScan']
        total+=wtotal;totalMoment+=z**wtotal
        counts['literalCompleteFullBandWords']+=1
    if allwords:
        mean=total/len(orders);moment=totalMoment/len(orders)
        assert mean<=model['entryEnergy']<=model['weightedGreenUpper']
        assert moment<=2
        counts['independentExactFullWordMeanAndMomentChecks']+=1
    if tau:
        jump=min(N//2,(2*d['cells']-3)*D);eta=F(2*tau,jump)*(z**jump-1)
        assert eta<1 and 1/(1-eta)<=2
        counts['exactRationalFiniteJumpTransferChecks']+=1
    else:assert model['entryEnergy']==0 and W==0
    counts['actualRetainedSemigroupEntries']+=1

# ALL tiny entries: true retained constraints + genuine span, no image reset.
tiny=[(4,2,(2,)),(5,2,(2,)),(6,2,(2,3)),(6,3,(3,)),(7,3,(3,)),
      (7,3,(2,3)),(8,4,(4,)),(8,4,(4,5,6))]
for N,H,G in tiny:
    for x in permutations(range(N)):
        if all(held(x,g)for g in G)and span(x,H):
            check_entry(x,H,G,allwords=True)
            counts['allTinyOrdinaryEntries']+=1

# Paid actual random prefixes, nonmultiple lengths and longer insertion chains.
for H in range(2,11):
    for trial in range(5):
        N=2*H+rng.randrange(1,3*H+1);q=rng.randrange(1,H+1)
        G=tuple(sorted({q,*rng.sample(range(q+1,2*H),min(2,2*H-q-1))}))
        raw=list(range(N));rng.shuffle(raw);a=tuple(raw);prefixW=prefixC=0
        prefix=tuple(sorted(set(G)|set(range(2*H,N)),reverse=True))
        for g in prefix:
            a,w,c=insertion(a,g);prefixW+=w;prefixC+=c
            counts['paidRealAcquisitionPasses']+=1
        assert all(held(a,g)for g in G)and span(a,H)
        check_entry(a,H,G,allwords=H<=4,conditional=trial==0)
        d=weighted_basis_data(N,H,G);b=a;W=C=0
        for g in d['basis']:b,w,c=insertion(b,g);W+=w;C+=c
        assert prefixC+C<=prefixC+d['ascendingBasisComparisonUpper']
        counts['sameInputPaidPrefixPlusBasisTransfers']+=1
        counts['paidAcquisitionComparisons']+=prefixC

# Explicit ALL-N thin primitive window: T=1, moves=cells-2, arbitrary longchains.
for H in (2,3,4,7,12,20):
    for cells in (3,4,6):
        for extra in (0,1):
            N=(cells-1)*H+(H if extra==0 else 1)
            p=thin_last_hole_profile(N,H);x=p['input'];G=p['generators']
            assert all(held(x,g)for g in G)and span(x,H)
            d=weighted_basis_data(N,H,G);assert d['basis']==(2*H-1,)and d['primitiveWeight']==d['maximumDeficit']==1
            model=actual_weighted_window_model(x,H,G,max_sites=256,max_blocks=100000)
            assert model['entryEnergy']==p['everyFullBandMoves']==d['cells']-2
            assert model['weightedGreenUpper']<=2*d['ascendingBasisMoveUpper']
            a=x
            for g in sorted(set(G)|set(range(2*H,N)),reverse=True):
                a,w,c=insertion(a,g);assert a==x and w==0 and c==N-g
                counts['thinSourceActuallyPaidFixedPrefixPasses']+=1;counts['thinSourcePaidComparisons']+=c
            for trial in range(4):
                order=list(range(H,2*H));rng.shuffle(order);a=x;W=0
                for g in order:a,w,_=insertion(a,g);W+=w
                assert W==p['everyFullBandMoves'];counts['thinSourceWholeWords']+=1
            check_entry(x,H,G,allwords=H<=4)
            counts['allsizeThinWeightSharpOrderSources']+=1

# Order boundary: cannot charge a large first gap by its OWN deficit when
# smaller primitive obligations have NOT been completed on the SAME history.
for H in range(5,17):
    N=3*H;x=tuple(3*(i%H)+i//H for i in range(N))
    assert sorted(x)==list(range(N))and held(x,H)and span(x,H)
    _,w,_=insertion(x,2*H-1)
    assert w==H-1>3 and not all(held(x,g)for g in range(H,2*H-1))
    counts['nonascendingOwnDeficitCounterexamples']+=1

for H in range(2,101):
    for q in (2,H):
        for G in ((q,),(q,q+1),tuple(range(q,2*q))):
            for N in (2*H,2*H+1,3*H,7*H+2):
                d=weighted_basis_data(N,H,G)
                assert d['ascendingBasisMoveUpper']<=3*d['mandatoryBasisScan']
                counts['allsizeScalarWeightedScanInequalities']+=1
assert weighted_basis_data(20,5,(2,),max_span=1)['status']=='UNKNOWN'
assert actual_weighted_window_model(tuple(range(20)),5,(2,),max_sites=1)['status']=='UNKNOWN'
assert thin_last_hole_profile(20,5,max_sites=1)['status']=='UNKNOWN'
counts['unknownNoCostOrInputChecks']=3
bad=actual_weighted_window_model((1,0,2,3),2,(1,))
assert bad['status']=='NOT_APPLICABLE';counts['actualRetainedPremiseRejections']=1
out=dict(section=463,counts=dict(counts),allNConditionalComparisonOptimum='U <= min_word max_entry C <= U+tau <=4U; N2H exact U',
         weightedGreenMean='EW <=2(cells-1)T + min(N_far,2(cells-2)D) <=2tau',
         weightedRisk='E exp(W/(6tau))<=2 when tau>0; actual conditional closed retained/span class',
         scope='Conditional actual S+span entrance; paid acquisition outside this price. Not final unrestricted optimal Shellsort or uniform INPUT average total.',notLeanVerified=True)
Path('scratch-root-weighted-apery-window-budget-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out))
