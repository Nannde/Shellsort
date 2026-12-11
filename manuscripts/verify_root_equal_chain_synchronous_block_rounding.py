"""Independent equal-chain rounding and exact static-block oracle audit.

Only the NEW bounded oracle is imported; no frozen verifier drivers.
Checks direct numerical inversions, list-run counting and full rank DP.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb
from pathlib import Path
from random import Random
import json
from scratch_root_equal_chain_block_oracle import optimize_equal_chain_energy

ROOT=Path(__file__).resolve().parent

def energy(x,w):
    return sum(w.get(j-i,0) for i in range(len(x)) for j in range(i+1,len(x))
               if x[i]>x[j])

def block(N,h,order):
    L=N//h;rank={r:k for k,r in enumerate(order)}
    return tuple(rank[i%h]*L+i//h for i in range(N))

def roundings(x,h):
    N=len(x);L=N//h
    return [block(N,h,sorted(range(h),key=lambda r:x[k*h+r])) for k in range(L)]

def lists_entry(h,L,colorword):
    a=[None]*(h*L);used=[0]*h
    for key,r in enumerate(colorword):a[r+h*used[r]]=key;used[r]+=1
    return tuple(a)

def unequal_block(N,h,order):
    out=[None]*N;key=0
    for r in order:
        for i in range(r,N,h):out[i]=key;key+=1
    return tuple(out)

def exact_rank_max(N,h,w):
    # Full old-chain rank-path DP, retains ALL nonblock entries.
    L=N//h
    @lru_cache(None)
    def f(counts):
        best=0
        for r in range(h):
            if counts[r]==L:continue
            p=r+h*counts[r]
            fee=sum(w.get(j-p,0) for j in range(p+1,N)
                    if j//h<counts[j%h])
            nxt=list(counts);nxt[r]+=1
            best=max(best,fee+f(tuple(nxt)))
        return best
    v=f((0,)*h)
    return v,f.cache_info().currsize

def insertion(x,word):
    a=list(x);W=C=0
    for g in word:
        assert 0<g<len(a)
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C

def main():
    counts=Counter();rng=Random(428)
    # All relative rank interleavings of two equal increasing lists.
    from itertools import combinations
    for L in range(1,9):
        for slots in combinations(range(2*L),L):
            aset=set(slots);A=tuple(sorted(aset));B=tuple(i for i in range(2*L) if i not in aset)
            S=[A[i]>B[i] for i in range(L)]
            for c in range(L):
                n=sum(A[i]>B[i+c] for i in range(L-c))
                assert L*n<=(L-c)*sum(S)
                for i in range(L-c):
                    if A[i]>B[i+c]:assert all(S[k] for k in range(i,i+c+1))
                counts['completeTwoListDiagonalInequalities']+=1
    # Complete small h-sorted entries; direct energy rounding for EACH
    # separate next gap and a combined static nonnegative objective.
    for N,h in ((4,2),(6,2),(6,3),(8,2),(8,4),(9,3)):
        L=N//h
        all_entries=0
        for x in permutations(range(N)):
            if any(x[i]>x[i+h] for i in range(N-h)):continue
            all_entries+=1;ys=roundings(x,h)
            weights=[{d:1 for d in range(g,N,g)} for g in range(1,N)]
            weights.append({d:(d*d+3*d+1)%7 for d in range(1,N)})
            for w in weights:
                e=energy(x,w);total=sum(energy(y,w) for y in ys)
                assert L*e<=total
                counts['allEntrySynchronousRoundingChecks']+=1
        counts['completeOldChainEntries']+=all_entries
    # Bounded exact global rank DP versus independent subset-order oracle.
    # All bounded cases plus weighted objectives beyond single-pass costs.
    for h in range(2,7):
        for L in range(1,6):
            N=h*L
            if (L+1)**h>50000:continue
            test_weights=[{d:1 for d in range(g,N,g)} for g in range(1,N)]
            test_weights += [{d:rng.randrange(5) for d in range(1,N)} for _ in range(3)]
            for w in test_weights:
                exact,states=exact_rank_max(N,h,w)
                got=optimize_equal_chain_energy(N,h,w)
                assert got['status']=='exact' and got['value']==exact
                z=block(N,h,got['lowestToHighestBlockOrder'])
                assert energy(z,w)==exact
                counts['independentAllEntryDPMaxima']+=1
                counts['independentAllEntryDPStates']+=states
                # Physical pair-count matrix tested without oracle formula.
                if h<=5:
                    expected=max(energy(block(N,h,p),w) for p in permutations(range(h)))
                    assert expected==exact
                    counts['allBlockOrderIndependentMaxima']+=1
                # Paid h-prefix and direct numerical next-pass attainment.
                if L>=2 and w and all(v==1 for v in w.values()):
                    first=min(w)
                    if w=={d:1 for d in range(first,N,first)}:
                        original=list(z)
                        for r in range(h):original[r::h]=reversed(original[r::h])
                        y,wh,ch=insertion(original,(h,))
                        assert y==z and wh==ch==h*comb(L,2)
                        _,wg,_=insertion(y,(first,))
                        assert wg==exact
                        counts['sameOriginalPaidTwoPassAttainers']+=1
    # Generic randomly interleaved larger entries and irregular weights.
    for h in range(2,13):
        for L in (2,3,5,8):
            for _ in range(5):
                colors=[r for r in range(h) for k in range(L)];rng.shuffle(colors)
                x=lists_entry(h,L,colors);w={d:rng.randrange(8) for d in range(1,h*L)}
                assert L*energy(x,w)<=sum(energy(y,w) for y in roundings(x,h))
                counts['largerWeightedRoundingChecks']+=1
    # Exact reported424 acquisition source vs the entire-entry oracle,
    # with no general closed-form optimality assertion outside these cases.
    rows=[]
    for L,q in ((2,3),(4,4),(4,5),(4,6),(6,6),(6,7),(8,8),(8,10),(10,12)):
        N=L*q;g=q+1;w={d:1 for d in range(g,N,g)}
        got=optimize_equal_chain_energy(N,q,w)
        value=(q-1)*comb(L,2)-comb(L,3)
        assert got['status']=='exact' and got['value']==value
        rows.append(dict(L=L,q=q,exactMoveMaximum=value,
                         order=got['lowestToHighestBlockOrder']))
        counts['exactConditionalAcquisitionCases']+=1
    # Unequal lengths: independent actual rank DP, block permutations,
    # padded roundings and exact charged removed-pair masses.
    for N in range(3,19):
        for h in range(2,min(6,N)+1):
            if N%h==0:continue
            lens=tuple(len(range(r,N,h)) for r in range(h))
            padN=h*((N+h-1)//h);delta=padN-N
            for g in range(1,N):
                w={d:1 for d in range(g,N,g)}
                @lru_cache(None)
                def f(st):
                    best=0
                    for r in range(h):
                        if st[r]==lens[r]:continue
                        p=r+h*st[r]
                        fee=sum(j//h<st[j%h] for j in range(p+g,N,g))
                        ns=list(st);ns[r]+=1
                        best=max(best,fee+f(tuple(ns)))
                    return best
                allmax=f((0,)*h)
                blockmax=max(energy(unequal_block(N,h,order),w)
                             for order in permutations(range(h)))
                error=sum(j//g for j in range(N,padN))
                assert blockmax<=allmax<=blockmax+error
                assert error<=delta*((padN-1)//g)
                counts['unequalChainAllEntryEnclosures']+=1
                # Concrete interleaving, h-sort it and append largest keys.
                x=list(range(N));rng.shuffle(x)
                for r in range(h):x[r::h]=sorted(x[r::h])
                extended=tuple(x)+tuple(range(N,padN))
                wp={d:1 for d in range(g,padN,g)}
                assert energy(extended,wp)==energy(x,w)
                ys=roundings(extended,h);L=padN//h
                lhs=0
                for y in ys:
                    kept=y[:N];rank={v:k for k,v in enumerate(sorted(kept))}
                    trimmed=tuple(rank[v] for v in kept)
                    assert energy(y,wp)-energy(trimmed,w)<=error
                    lhs+=energy(trimmed,w)+error
                    counts['actualPaddingRemovedPairBounds']+=1
                assert L*energy(x,w)<=lhs
    # Irregular nonnegative distance weights use the full padding mass,
    # rather than the special target-gap floor formula.
    for N,h in ((7,3),(11,4),(17,5),(23,7)):
        padN=h*((N+h-1)//h)
        for _ in range(15):
            x=list(range(N));rng.shuffle(x)
            for r in range(h):x[r::h]=sorted(x[r::h])
            wp={d:rng.randrange(6) for d in range(1,padN)}
            w={d:v for d,v in wp.items() if d<N}
            extra=sum(wp[j-i] for j in range(N,padN) for i in range(j))
            extended=tuple(x)+tuple(range(N,padN));ys=roundings(extended,h)
            assert energy(extended,wp)==energy(x,w)
            charged=0
            for y in ys:
                kept=y[:N];rank={v:k for k,v in enumerate(sorted(kept))}
                trimmed=tuple(rank[v] for v in kept)
                assert energy(y,wp)-energy(trimmed,w)<=extra
                charged+=energy(trimmed,w)+extra
            assert (padN//h)*energy(x,w)<=charged
            counts['weightedUnequalPaddingCases']+=1
    # Forced limits never supply a value/order; validation is explicit.
    for kwargs in (dict(max_chains=1),dict(max_states=2),dict(max_additions=0),
                   dict(max_matrix_terms=0)):
        out=optimize_equal_chain_energy(12,3,{1:1},**kwargs)
        assert out['status']=='UNKNOWN' and 'value' not in out and 'lowestToHighestBlockOrder' not in out
        counts['unknownLimitChecks']+=1
    for N,h,w in ((7,3,{1:1}),(6,2,{1:-1}),(6,2,{6:1})):
        try:optimize_equal_chain_energy(N,h,w)
        except ValueError:counts['invalidModelRejections']+=1
        else:raise AssertionError('invalid model accepted')
    # Static theorem MUST NOT become sequential suffix compression.
    x=(2,0,4,1,5,3);_,whole,_=insertion(x,(3,1))
    worst_blocks=max(insertion(block(6,2,p),(3,1))[1] for p in permutations(range(2)))
    assert (whole,worst_blocks)==(5,4)
    counts['sequentialBoundaryCounterexamples']=1
    result=dict(scope='Exact ALL-entry static nonnegative distance-inversion block maximum for equal old chains; not sequential suffix/comparison compression',
                leanVerified=False,**dict(counts),acquisitionRows=rows)
    (ROOT/'scratch-root-equal-chain-synchronous-block-rounding-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
