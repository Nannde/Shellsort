"""Independent numeric-fee certification of ALL canonical suffix prices.

No old verifier drivers or exploratory JSON used. Enumerates the full
hole-word family independently; numeric insertion replaces ALL cost
edges before checking rational duals and attaining cycles.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
from random import Random
import json

from scratch_root_canonical_cofinite_suffix_optimizer import canonical_suffix_optimum
from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer

ROOT=Path(__file__).resolve().parent


def insertion(x,word,marker=None):
    a=list(x);W=C=wm=cm=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i;is_marked=key==marker
            while j>=g:
                C+=1;cm+=is_marked
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;wm+=is_marked
            a[j]=key
    return tuple(a),W,C,wm,cm


def held(x,gens):
    return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def numeric_edge(a,r,word,shift=0,N=None):
    q=len(a);a=tuple(t+shift for t in a)
    B=sorted(s+q*k for s in range(q) for k in range(a[s]))
    z=r+q*a[r]
    if N is None:N=q*(max(a)+1)
    assert z<N and (not B or B[-1]<N)
    x=[None]*N
    for key,i in enumerate(B):x[i]=key
    marker=len(B);x[z]=marker;key=marker+1
    for i in range(N):
        if x[i] is None:x[i]=key;key+=1
    _,_,_,w,c=insertion(x,word,marker)
    return w,c


def raw_finite_max(N,gens,word,alpha=1,beta=0):
    q=min(gens);caps=tuple(len(range(r,N,q)) for r in range(q))
    @lru_cache(None)
    def f(a):
        if a==caps:return 0
        B={s+q*k for s in range(q) for k in range(a[s])}
        best=-1
        for r in range(q):
            if a[r]==caps[r]:continue
            z=r+q*a[r]
            if any(z-h>=0 and z-h not in B for h in gens):continue
            w,c=numeric_edge(a,r,word,N=N)
            nxt=list(a);nxt[r]+=1
            best=max(best,alpha*w+beta*c+f(tuple(nxt)))
        assert best>=0
        return best
    return f((0,)*q)


def semigroup_holes(gens):
    # Independent positive closure to a q-consecutive membership run.
    q=min(gens);present={0};n=1;run=0;holes=[]
    while run<q:
        if any(n-h in present for h in gens):
            present.add(n);run+=1
        else:holes.append(n);run=0
        n+=1
    return holes


def canonical(gens,word,N):
    holes=set(semigroup_holes(gens));seen=set();out=[];deleted=[];after=False
    for g in word:
        if after or g not in holes or g in seen:
            deleted.append(g);continue
        out.append(g);seen.add(g)
        if g==1:after=True
    assert after
    return tuple(out),sum(max(0,N-g) for g in deleted)


def main():
    counts=Counter();results=[];rng=Random(431)
    for gens,expected_move,expected_cmp,expected_pareto in [
        ((3,4),'1','7/3',{('4/3',1),('1',2)}),
        ((4,5),'5/4','7/2',{('5/2',1),('3/2',2),('5/4',3)})]:
        out=canonical_suffix_optimum(gens)
        assert out['status']=='exact'
        holes=semigroup_holes(gens);assert out['holes']==holes
        extras=[g for g in holes if g!=1]
        expected={pi+(1,) for k in range(len(extras)+1) for pi in permutations(extras,k)}
        actual={tuple(row['word']) for row in out['rows']}
        assert actual==expected and len(actual)==len(out['rows'])
        assert out['minimumMovePrice']==expected_move
        assert out['minimumComparisonPrice']==expected_cmp
        assert {(p['movePrice'],p['passes']) for p in out['pareto']}==expected_pareto
        counts['completeCanonicalAlphabetsAndWordFamilies']+=1
        base=build_anchored_rank_transfer(gens,())
        q=base['q'];states=base['states'];geometry=base['edges']
        finite_min={N:[None,None,None] for N in (6,8,12,19,28)}
        for row in out['rows']:
            word=tuple(row['word']);cert=row['certificate'];rho=Fraction(row['movePrice'])
            den=cert['denominator'];num=cert['numerator'];P=cert['potentialScaled']
            assert rho==Fraction(num,den)
            edges=[]
            for u,v,r,_ in geometry:
                # Entire fixed-word fee measured on an ordinary numeric
                # source. No binary trajectory or optimization imported.
                w,c=numeric_edge(states[u],r,word)
                assert den*w<=num+P[v]-P[u]
                edges.append((u,v,r,w))
                counts['independentLiteralNumericAllWordEdgeFees']+=1
            cyc=[edges[ei] for ei in cert['cycleEdges']]
            assert all(cyc[j][1]==cyc[(j+1)%len(cyc)][0] for j in range(len(cyc)))
            assert sum(e[3] for e in cyc)*den==num*len(cyc)
            assert all(den*w==num+P[v]-P[u] for u,v,r,w in cyc)
            assert row['comparisonPrice']==str(rho+len(word))
            counts['independentAllEdgeDualAndCyclePriceCertificates']+=1
            # A cycle-price certificate is not a finite optimum. Check
            # finite ordinary capacity paths independently for every word,
            # separately for W,C and the SAME-input joint W+C objective.
            for N in finite_min:
                for oi,(alpha,beta) in enumerate(((1,0),(0,1),(1,1))):
                    value=raw_finite_max(N,gens,word,alpha,beta)
                    old=finite_min[N][oi]
                    finite_min[N][oi]=value if old is None else min(old,value)
                    counts['independentAllWordFiniteObjectiveMaxima']+=1
        # Leading joint costs derived from same-input records, not by
        # adding separately attained finite W/C maxima.
        for alpha,beta in ((1,0),(0,1),(1,1),(3,1),(4,1),(1,5)):
            slope=min((alpha+beta)*Fraction(z['movePrice'])+beta*len(z['word'])
                      for z in out['rows'])
            frontier=min((alpha+beta)*Fraction(p['movePrice'])+beta*p['passes']
                         for p in out['pareto'])
            assert slope==frontier
            counts['weightedAllScheduleLeadingFrontiers']+=1
        if gens==(4,5):
            restricted=min(Fraction(z['movePrice']) for z in out['rows']
                           if all(g<5 for g in z['word']))
            assert restricted==Fraction(7,5)>Fraction(out['minimumMovePrice'])
            counts['largerGapStrictConditionalImprovements']+=1
        results.append(dict(result=out,finiteMinima={str(k):v for k,v in finite_min.items()}))
    # Canonical deletion checked on ALL small allowed ordinary entries.
    # Words intentionally include held gaps, repeats and post1 scans.
    for gens in ((2,3),(3,4),(4,5)):
        for N in range(2,9):
            alphabet=tuple(sorted(set((1,2,min(gens),max(gens),N+1))))
            words=[tuple(word)+(1,2,1) for word in product(alphabet,repeat=2)]
            for x in permutations(range(N)):
                if not held(x,gens):continue
                for word in words:
                    can,scan=canonical(gens,word,N)
                    y,W,C,_,_=insertion(x,word)
                    z,w,c,_,_=insertion(x,can)
                    assert y==z==tuple(range(N)) and W==w and C==c+scan
                    counts['completeEntryCanonicalDeletionIdentities']+=1
    # An actual prefix is paid on the SAME original input on both sides.
    for _ in range(300):
        N=rng.randrange(6,35);gens=rng.choice(((2,3),(3,4),(4,5)))
        x=list(range(N));rng.shuffle(x)
        prefix=tuple(reversed(gens))
        word=tuple(rng.randrange(1,N+4) for _ in range(8))+(1,2,1)
        can,scan=canonical(gens,word,N)
        y,W,C,_,_=insertion(x,prefix+word)
        z,w,c,_,_=insertion(x,prefix+can)
        assert y==z==tuple(range(N)) and W==w and C==c+scan
        counts['sameOriginalPaidPrefixCanonicalIdentities']+=1
    # All legal short words, even those lacking1, are checked for actual
    # universality and then compared to the canonical finite optimum.
    for gens,N in (((3,4),5),((4,5),6)):
        entries=[x for x in permutations(range(N)) if held(x,gens)]
        best=[None,None,None]
        for length in range(4):
            for word in product(range(1,N),repeat=length):
                values=[insertion(x,word) for x in entries]
                universal=all(z[0]==tuple(range(N)) for z in values)
                if not universal:continue
                assert 1 in word
                can,scan=canonical(gens,word,N)
                for z,x in zip(values,entries):
                    c=insertion(x,can)
                    assert z[1]==c[1] and z[2]==c[2]+scan
                fees=[max(z[1] for z in values),max(z[2] for z in values),
                      max(z[1]+z[2] for z in values)]
                for i,v in enumerate(fees):
                    best[i]=v if best[i] is None else min(best[i],v)
                counts['completeSmallLegalSortingWordChecks']+=1
        canonical_words=[z['word'] for R in results if R['result']['generators']==gens
                         for z in R['result']['rows'] if all(g<N for g in z['word'])]
        for i,(alpha,beta) in enumerate(((1,0),(0,1),(1,1))):
            exact=min(raw_finite_max(N,gens,word,alpha,beta) for word in canonical_words)
            assert exact<=best[i]
            counts['smallAllWordCanonicalMinimaxEnclosures']+=1
    for kwargs in ({'max_words':1},{'max_states':1},{'max_total_cycle_work':1},
                   {'max_total_edge_work':1},{'max_window':1}):
        out=canonical_suffix_optimum((4,5),**kwargs)
        assert out['status']=='UNKNOWN' and 'minimumMovePrice' not in out
        counts['honestOptimizerLimits']+=1
    one=canonical_suffix_optimum((1,))
    assert one['status']=='exact' and one['moveOptimalWords']==[[]]
    assert one['minimumMovePrice']==one['minimumComparisonPrice']=='0'
    counts['alreadySortedDegenerateOptima']+=1
    audit=dict(section=431,leanVerified=False,
               scope='ALL legal suffix schedules on a fixed cofinite retained class; no free prefix acquisition',
               counts=dict(counts),optimizations=results)
    (ROOT/'scratch-root-canonical-cofinite-suffix-minimax-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=431,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
