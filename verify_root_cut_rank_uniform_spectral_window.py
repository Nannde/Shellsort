"""Independent whole-Q rank-block transport and uniform spectral window audit.

No frozen verifier drivers. Cross-block rank relabeling, numerical-label
distance, retained lag cut budget, SAME-word costs and independent
finite all-input maxima checked explicitly. Writes only442audit.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from random import Random
import json

from scratch_root_cut_rank_block_transfer import (
    rank_block_transport,inversions,semigroup_cut_budget,
    additive_finite_spectral_certificate)
from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer,certify_cycle_price
from scratch_root_canonical_cofinite_suffix_optimizer import canonical_suffix_optimum

ROOT=Path(__file__).resolve().parent


def run(x,word):
    a=list(x);W=C=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C


def record_sum(x,word,n):
    a=tuple(x);R=0
    for g in word:
        if g<n:
            for r in range(g):
                low=n
                for i in range(r,n,g):
                    if a[i]<low:R+=1;low=a[i]
        a=run(a,(g,))[0]
    return R


def held(x,gens):
    return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def raw_finite_max(N,gens,word):
    from functools import lru_cache
    q=min(gens);caps=tuple(len(range(r,N,q)) for r in range(q))
    @lru_cache(None)
    def f(a):
        if a==caps:return 0
        B={r+q*j for r in range(q) for j in range(a[r])};best=-1
        for r in range(q):
            if a[r]==caps[r]:continue
            z=r+q*a[r]
            if any(z-g>=0 and z-g not in B for g in gens):continue
            # Literal ordinary permutation realizes this marked rank.
            x=[None]*N
            for key,i in enumerate(sorted(B)):x[i]=key
            marker=len(B);x[z]=marker;key=marker+1
            for i in range(N):
                if x[i] is None:x[i]=key;key+=1
            arr=list(x);fee=0
            for g in word:
                for i in range(g,N):
                    key=arr[i];j=i
                    while j>=g and arr[j-g]>key:
                        arr[j]=arr[j-g];j-=g;fee+=key==marker
                    arr[j]=key
            nxt=list(a);nxt[r]+=1
            best=max(best,fee+f(tuple(nxt)))
        assert best>=0
        return best
    v=f((0,)*q)
    return v,f.cache_info().currsize


def compositions(n):
    for mask in range(1<<(n-1)):
        out=[];last=0
        for i in range(1,n):
            if mask>>(i-1)&1:out.append(i-last);last=i
        out.append(n-last);yield tuple(out)


def main():
    counts=Counter();rng=Random(442);finite=[];moments=[]
    # Whole-word metric is checked with the SAME fixed word on x,
    # its block-rank relabeling and every local block.
    words=[(1,),(2,1),(3,2,1),(2,4,1),(3,1,2,1),(7,4,2,1),(1,)*9]
    for N in range(2,7):
        for x in permutations(range(N)):
            for lengths in compositions(N):
                tr=rank_block_transport(x,lengths);y=tr['blockRankInput']
                cross=sum(x[i]>x[j] for i in range(N) for j in range(i+1,N)
                          if next(k for k in range(len(lengths)) if i<sum(lengths[:k+1]))
                          !=next(k for k in range(len(lengths)) if j<sum(lengths[:k+1])))
                assert cross==tr['crossBlockInversions']==inversions(tr['numericalLabelMap'])
                counts['completeOriginalRankBlockDistanceIdentities']+=1
                # Avoid redundant all-word checks for every partition at
                # N6; still all distances independently enumerated.
                choices=words if N<=5 or len(lengths) in (1,N,2) else words[:2]
                for word in choices:
                    wx=run(x,word)[1];wy=run(y,word)[1]
                    local=sum(run(b,word)[1] for b in tr['localBlocks'])
                    assert wy==local and abs(wx-local)<=cross
                    counts['sameWholeWordBlockLipschitzAndAdditivityChecks']+=1
    sets=[(2,3),(3,4),(4,5),(3,5,7),(4,6,9),(6,10,15)]
    for gens in sets:
        info=semigroup_cut_budget(gens);assert info['status']=='exact'
        c=info['conductor'];A=info['firstHoleMoment']
        S=[False]*(2*c+1);S[0]=True
        for n in range(1,len(S)):S[n]=any(n>=g and S[n-g] for g in gens)
        holes=[h for h in range(1,c) if not S[h]]
        assert sum(holes)==A and len(holes)==info['genus']
        assert A<=c*(c-1)//2
        moments.append(dict(generators=gens,conductor=c,firstHoleMoment=A))
        for N in range(2,9):
            for x in permutations(range(N)):
                if not held(x,gens):continue
                for cut in range(1,N):
                    cross=sum(x[i]>x[j] for i in range(cut) for j in range(cut,N))
                    assert cross<=A
                    assert all(j-i in holes for i in range(cut) for j in range(cut,N) if x[i]>x[j])
                    counts['completeRetainedCutFirstMomentBounds']+=1
    # Independent finite raw-count paths calculate actual B_Q(n),
    # NOT an independently attained per-rank/stage sum.
    for gens,word in [((2,3),(1,)),((2,3),(1,)*100),((3,4),(2,1)),
                      ((3,4),(5,2,1)),((4,5),(3,2,1)),((4,5),(7,6,3,1)),
                      ((4,5),(6,3,1)),((3,5,7),(4,2,1)),
                      ((4,6,9),(5,3,1)),((3,4),(2,))]:
        info=semigroup_cut_budget(gens);A=info['firstHoleMoment']
        graph=build_anchored_rank_transfer(gens,word);cert=certify_cycle_price(graph)
        assert cert['status']=='exact';rho=Fraction(cert['mean'])
        maxima={}
        for N in list(range(1,17))+[21,28]:
            B,states=raw_finite_max(N,gens,word)
            assert B<=N*rho<=B+A
            cc=additive_finite_spectral_certificate(N,B,A)
            assert cc['movePriceLower']<=rho<=cc['movePriceUpper']
            counts['independentRawFiniteSpectralAdditiveWindows']+=1
            counts['independentRawRankPathStates']+=states
            maxima[N]=B
            finite.append(dict(generators=gens,word=word,N=N,actualMaximum=B,
                               spectralPrice=str(rho),cutBudget=A))
        for n in range(1,9):
            for m in range(1,9):
                assert maxima[n]+maxima[m]<=maxima[n+m]<=maxima[n]+maxima[m]+A
                counts['independentFiniteWholeWordAlmostAdditivityChecks']+=1
    # Conditional ALL-word optimization has the SAME additive boundary
    # for every canonical word, so its minimum remains controlled.
    for q in (2,3,4):
        opt=canonical_suffix_optimum((q,q+1));assert opt['status']=='exact'
        A=semigroup_cut_budget((q,q+1))['firstHoleMoment']
        mu=Fraction(opt['minimumMovePrice'])
        for N in (2,4,6,8,11):
            best=None
            for row in opt['rows']:
                B,_=raw_finite_max(N,(q,q+1),row['word'])
                best=B if best is None else min(best,B)
            assert best<=N*mu<=best+A
            counts['independentAllWordConditionalOptimumWindows']+=1
    # Numeric comparison correction is still the full local record sum.
    # This tests that move block transfer has NOT hidden extra comparisons.
    for _ in range(300):
        n=rng.randrange(2,12);k=rng.randrange(2,6);N=n*k
        x=list(range(N));rng.shuffle(x)
        tr=rank_block_transport(x,[n]*k);y=tr['blockRankInput']
        word=tuple(rng.randrange(1,N+4) for _ in range(8))+(1,)
        _,wx,cx=run(x,word);_,wy,cy=run(y,word)
        locals=[run(b,word) for b in tr['localBlocks']]
        boundary=sum(record_sum(b,word,n) for b in tr['localBlocks'][1:])
        boundary+=sum(max(0,N-g) for g in word if g>=n)
        assert wy==sum(z[1] for z in locals)
        assert cy==sum(z[2] for z in locals)+boundary
        assert abs(wx-wy)<=tr['crossBlockInversions']
        assert abs(cx-cy)<=tr['crossBlockInversions']
        counts['sameWordComparisonRecordBoundaryPreservationChecks']+=1
    # Classical first-hole moment and the new ALL-q finite reverse size.
    for q in list(range(2,501))+[10**3,10**6,10**12]:
        A=q*(q-1)*(q*q-1)//6;c=q*(q-1);n=A+2*c
        assert n>=2*c and A<n and Fraction(n,n-c)<=2
        assert Fraction(A,n)<1
        if q<=500:
            info=semigroup_cut_budget((q,q+1))
            assert info['firstHoleMoment']==A
        counts['allParameterConsecutiveMomentAndReverseSizeChecks']+=1
    # Sorted repeated1 is an explicit failed comparison analogue.
    for t in (1,2,10,100,1000):
        n=7;_,W,C=run(tuple(range(n)),(1,)*t)
        assert W==0 and t*n-C==t
        counts['passIndependentRawComparisonWindowCounterchecks']+=1
    audit=dict(section=442,leanVerified=False,
               scope='Exact whole-word cut-rank transport and uniform finite spectral additive window; unknown all-input budgets not inferred from samples',
               reusedTheorems=['307 adjacent numeric label whole-Q Lipschitz','432 true direct-sum move additivity','430/439 conditional spectral and periodic completeness'],
               counts=dict(counts),cutMoments=moments,finiteSpectralWindows=finite)
    (ROOT/'scratch-root-cut-rank-uniform-spectral-window-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=442,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
