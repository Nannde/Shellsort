"""Independent FULL actual band nested-neighborhood / sparseC6 audit.

No frozen driver imports or writes. Literal insertion and conceptual
successful exchanges preserve ONE full history. Writes444audit only.
No graph certificate is promoted to a move/comparison complexity bound.
"""
from collections import Counter
from itertools import permutations,combinations
from pathlib import Path
from random import Random
import json

from scratch_root_full_band_nested_elimination import (
    full_band_nested_elimination,sparse_record_induced_six_cycle)

ROOT=Path(__file__).resolve().parent


def barrier(x,m):
    return all(x[i]<x[j] for i in range(len(x)) for j in range(i+2*m,len(x)))


def active(x,m):
    return {(i,j) for i in range(len(x)) for j in range(i+m,min(len(x),i+2*m)) if x[i]>x[j]}


def literal_shift_pass(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C


def independent_nested(x,m,L,R,counts,*,all_subsets=False):
    E=active(x,m)
    assert all((i in L and j in R) for i,j in E) and not L.intersection(R)
    left_sets=[set(c) for k in range(len(L)+1) for c in combinations(sorted(L),k)] if all_subsets else [set(L)]
    right_sets=[set(c) for k in range(len(R)+1) for c in combinations(sorted(R),k)] if all_subsets else [set(R)]
    for A in left_sets:
        for B in right_sets:
            if A:
                p=max(A);neighbors=[q for q in B if (p,q) in E]
                sets=[]
                for q in neighbors:
                    actual={i for i in A if (i,q) in E}
                    assert actual=={i for i in A if x[i]>x[q]}
                    sets.append(actual)
                assert all(a<=b or b<=a for a in sets for b in sets)
                if neighbors:
                    q=max(neighbors,key=lambda r:x[r]);C={i for i in A if (i,q) in E}
                    assert all((i,j) in E for i in C for j in neighbors)
                    counts['independentBisimplicialCoveredBicliques']+=1
            if B:
                q=min(B);neighbors=[p for p in A if (p,q) in E]
                sets=[]
                for p in neighbors:
                    actual={j for j in B if (p,j) in E}
                    assert actual=={j for j in B if x[p]>x[j]}
                    sets.append(actual)
                assert all(a<=b or b<=a for a in sets for b in sets)
            counts['independentBothSideInducedSubgraphNestedChecks']+=1
    # Direct forbidden-cycle check, independent of the elimination code.
    # Complete cycle enumeration is for the COMPLETE SMALL-state audit;
    # larger reachable histories already check the exact nested formula.
    # Do not silently start an exponential large diagnostic enumeration.
    for k in range(3,min(len(L),len(R))+1) if len(x)<=8 else ():
        for a in combinations(sorted(L),k):
            for b in combinations(sorted(R),k):
                edges={(i,j) for i in a for j in b if (i,j) in E}
                if len(edges)!=2*k:continue
                if not all(sum(i==u for i,j in edges)==2 for u in a):continue
                if not all(sum(j==v for i,j in edges)==2 for v in b):continue
                seen={('L',a[0])};todo=list(seen)
                while todo:
                    side,v=todo.pop()
                    nxt={('R',j) for i,j in edges if i==v} if side=='L' else {('L',i) for i,j in edges if j==v}
                    for u in nxt-seen:seen.add(u);todo.append(u)
                assert len(seen)<2*k # connected degree2 would be an induced C_(2k)
                counts['directPotentialLongCycleDegreeTests']+=1
            counts['directBalancedInducedSubsetCycleScans']+=1


def check_state(x,m,L,R,counts,*,subsets=False):
    cert=full_band_nested_elimination(x,m,left_roles=L,right_roles=R)
    assert cert['status']=='exact' and set(map(tuple,cert['edges']))==active(x,m)
    independent_nested(x,m,L,R,counts,all_subsets=subsets)
    counts['exactCurrentFullBandGeometryCertificates']+=1


def actual_history(x,m,word,counts,*,subsets=False):
    a=list(x);initial=active(a,m);L={i for i,j in initial};R={j for i,j in initial}
    check_state(a,m,L,R,counts,subsets=subsets)
    for g in word:
        expected={e for e in active(a,m) if e[1]-e[0]==g}
        before=tuple(a);swaps=[];C=0
        for i in range(g,len(a)):
            j=i
            while j>=g:
                C+=1
                if a[j-g]<a[j]:break
                pair=(j-g,j);swaps.append(pair);a[j-g],a[j]=a[j],a[j-g];j-=g
                assert barrier(a,m) and active(a,m)<=initial
                check_state(a,m,L,R,counts)
                counts['actualSuccessfulMicrostateNestedChecks']+=1
        reference,W,cc=literal_shift_pass(before,g)
        assert tuple(a)==reference and len(swaps)==W and C==cc
        assert set(swaps)==expected and len(swaps)==len(expected)
        assert all(before[i]>=a[i] for i in L) and all(before[j]<=a[j] for j in R)
        check_state(a,m,L,R,counts,subsets=subsets)
        counts['sameOriginalCompleteInsertionMatchingPasses']+=1
    counts['sameOriginalWholeBandHistories']+=1


def main():
    counts=Counter();rng=Random(444)
    # All ordinary small states qualifying by the true physical barrier.
    for N in range(1,9):
        for x in permutations(range(N)):
            for m in range(1,N+1):
                if not barrier(x,m):continue
                E=active(x,m);L={i for i,j in E};R={j for i,j in E}
                check_state(x,m,L,R,counts,subsets=N<=6)
                counts['completeSmallOrdinaryBarrierStates']+=1
                if N<=6:
                    band=tuple(range(m,min(2*m,N)))
                    words=list(permutations(band))
                    # Retained repeats and arbitrary initial-prefix order
                    # are actual operations, not extra sampled edges.
                    if band:words.append(band+(band[0],)+tuple(reversed(band)))
                    for word in words:actual_history(x,m,word,counts,subsets=False)
    # Reach real lower-band entries by executing ALL older gaps on the
    # same arbitrary original input. All prefix fees are counted, not reset.
    prefixW=prefixC=0
    for N in (9,12,17,24,31,48,65):
        for _ in range(18):
            original=list(range(N));rng.shuffle(original);a=tuple(original)
            m=rng.randrange(1,max(2,N//3+1));older=list(range(2*m,N));rng.shuffle(older)
            for g in older:
                a,w,c=literal_shift_pass(a,g);prefixW+=w;prefixC+=c
                counts['genuinelyExecutedPaidOlderPasses']+=1
            assert barrier(a,m)
            band=list(range(m,min(2*m,N)));rng.shuffle(band)
            if band:band+=rng.choices(band,k=3)
            actual_history(a,m,tuple(band),counts)
            counts['actualPaidPrefixLowerBandEntries']+=1
    #412 ALL-parameter explicit C6, tested at growing n and p. Chords
    #are independently checked against actual ordinary values/gaps.
    for p in range(3,9):
        for scale in (2,3,5):
            n=scale*4**(p-1);w=sparse_record_induced_six_cycle(p,n)
            x=w['input'];L=w['left'];R=w['right'];offsets={4**j for j in range(p)}
            E={(l,r) for l in L for r in R if r-l-n in offsets and x[l]>x[r]}
            assert E==set(w['selectedEdges']) and len(E)==6
            assert all(sum(l==a for a,b in E)==2 for l in L)
            assert all(sum(r==b for a,b in E)==2 for r in R)
            # Connected cycle explicitly walks through all six vertices.
            cycle=[(0,n+4),(3,n+4),(3,n+19),(15,n+19),(15,n+16),(0,n+16)]
            assert set(cycle)==E
            chords={(l,r) for l in L for r in R if n<=r-l<2*n and x[l]>x[r]}-E
            assert chords=={(0,n+19),(3,n+16)}
            assert {r-l for l,r in chords}=={n+13,n+19}
            # Restrict full graph to the same six vertices; helper's
            # O(N^2) guard should NOT be bypassed on huge diagnostic arrays.
            neighborhoods=[{l for l in L if n<=r-l<2*n and x[l]>x[r]} for r in (n+16,n+19)]
            assert neighborhoods[0]>=neighborhoods[1]
            counts['allParameterSparseC6AndActualFullChordChecks']+=1
    # Upper gate is essential without the span barrier: minimal explicit
    # selected interval graph can contain C6 even for all inverse endpoints.
    # Resource / applicability boundaries cannot return a cost certificate.
    assert full_band_nested_elimination((3,2,1,0),1)['status']=='NOT_APPLICABLE'
    assert full_band_nested_elimination(tuple(range(100)),5,max_pairs=1)['status']=='UNKNOWN'
    empty=full_band_nested_elimination(tuple(range(7)),2);assert empty['status']=='exact' and not empty['edges']
    counts['limitsAndInvalidBarrierAndEmptyGraphChecks']+=3
    audit=dict(section=444,leanVerified=False,
               scope='FULL actual band inverse graph admits fixed physical nested-neighborhood elimination; sparse412 has inducedC6 with real FULL chords; no complexity bound',
               counts=dict(counts),actualOlderPrefixCosts=dict(moves=prefixW,comparisons=prefixC),
               classicalReference='Bruhn--Charbit--Schaudt--Telle, The graph formulation of the union-closed sets conjecture, Theorem8 (standard chordal bipartite characterization)')
    (ROOT/'scratch-root-full-band-nested-elimination-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
