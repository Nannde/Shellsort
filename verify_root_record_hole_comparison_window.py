"""Independent actual record/acquisition/joint window audit; writes443audit.

No frozen verifier driver is run.  Literal insertion, independent boolean
semigroup closure, all ordinary small retained inputs, and raw finite
rank-path maxima are checked against safe arithmetic/spectral modules.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from pathlib import Path
from random import Random
import json

from scratch_root_record_hole_acquisition_budget import (
    record_hole_acquisition_budget,whole_word_joint_window)
from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer,certify_cycle_price
from scratch_root_canonical_cofinite_suffix_optimizer import canonical_suffix_optimum

ROOT=Path(__file__).resolve().parent
WEIGHTS=((1,0),(0,1),(1,1),(2,1))


def closure(gens,limit):
    s=[False]*(limit+1);s[0]=True
    for h in range(1,limit+1):s[h]=any(h>=g and s[h-g] for g in gens)
    return s


def held(x,gens):
    return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def run(x,word,gens=None):
    a=list(x);W=C=R=0;rows=[];retained=tuple(gens) if gens else None
    for g in word:
        before=tuple(a);records=0;sites=[]
        for r in range(min(g,len(a))):
            low=float('inf')
            for i in range(r,len(a),g):
                if a[i]<low:low=a[i];records+=1;sites.append(i)
        w=c=0
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<key:break
                a[j]=a[j-g];w+=1;j-=g
            a[j]=key
        assert c==w+len(a)-records
        if retained:
            assert held(before,retained) and held(a,retained+(g,))
            retained=retained+(g,)
        rows.append(dict(gap=g,W=w,C=c,R=records,recordSites=sites))
        W+=w;C+=c;R+=records
    assert C==W+len(word)*len(a)-R
    return tuple(a),W,C,R,rows


def reduced_words(gens):
    # Full finite alphabet, independent boolean closure, no module oracle.
    bound=max(gens)**2+max(gens)
    initial=closure(gens,bound)
    holes=tuple(h for h in range(1,bound+1) if not initial[h])
    assert all(initial[-max(gens):])
    def rec(prefix,old):
        s=closure(old,bound)
        yield prefix
        for g in holes:
            if not s[g]:yield from rec(prefix+(g,),old+(g,))
    return tuple(rec((),tuple(gens)))


def raw_joint_max(N,gens,word):
    q=min(gens);caps=tuple(len(range(r,N,q)) for r in range(q))
    @lru_cache(None)
    def dp(a):
        if a==caps:return (0,)*len(WEIGHTS)
        B={r+q*j for r in range(q) for j in range(a[r])};best=[-1]*len(WEIGHTS)
        for r in range(q):
            if a[r]==caps[r]:continue
            z=r+q*a[r]
            if any(z-g>=0 and z-g not in B for g in gens):continue
            # Complete the marker's LOW/HIGH classes by ordinary keys;
            # count comparisons attributed to the SAME inserted key.
            marker=len(B);x=[None]*N
            for key,i in enumerate(sorted(B)):x[i]=key
            x[z]=marker;key=marker+1
            for i in range(N):
                if x[i] is None:x[i]=key;key+=1
            w=c=0
            for g in word:
                for i in range(g,N):
                    key=x[i];j=i
                    while j>=g:
                        c+=key==marker
                        if x[j-g]<key:break
                        x[j]=x[j-g];j-=g;w+=key==marker
                    x[j]=key
            nxt=list(a);nxt[r]+=1;tail=dp(tuple(nxt))
            for k,(alpha,beta) in enumerate(WEIGHTS):
                best[k]=max(best[k],alpha*w+beta*c+tail[k])
        assert min(best)>=0
        return tuple(best)
    answer=dp((0,)*q)
    return answer,dp.cache_info().currsize


def main():
    counts=Counter();rng=Random(443);certs=[];samples=[]
    families=((2,3),(3,4),(4,5),(3,5,7),(4,6,9),(6,10,15))
    for gens in families:
        words=reduced_words(gens) if min(gens)<=4 and max(gens)<=7 else None
        if words is None:
            words=[]
            for _ in range(100):
                old=tuple(gens);word=[];s=closure(old,1000)
                while not s[1]:
                    choices=[h for h in range(1,len(s)) if not s[h]]
                    g=rng.choice(choices);word.append(g);old=old+(g,);s=closure(old,1000)
                words.append(tuple(word))
            words=tuple(dict.fromkeys(words))
        # Independent exact arithmetic including all newly acquired holes,
        # not just the multiples used to prove the budget.
        for word in words:
            cert=record_hole_acquisition_budget(gens,word);assert cert['status']=='exact'
            old=tuple(gens);bound=max(gens)**2+max(gens)
            s=closure(old,bound);A=sum(h for h in range(1,bound+1) if not s[h])
            assert A==cert['initialFirstHoleMoment']
            paid=set();P=0
            for row,g in zip(cert['steps'],word):
                assert not s[g]
                m=next(k for k in range(2,bound+2) if k*g>bound or s[k*g])
                assert row['firstReturnMultiple']==m*g
                old=old+(g,);nxt=closure(old,bound)
                new={h for h in range(1,bound+1) if not s[h] and nxt[h]}
                assert not paid.intersection(new);paid.update(new)
                assert {k*g for k in range(1,m)}<=new
                assert sum(new)==row['acquiredHoleMoment']
                assert m*g<=2*sum(new);P+=m*g;s=nxt
                counts['independentDisjointHoleAcquisitionSteps']+=1
            assert P==cert['allLengthRecordBudget']<=2*sum(paid)<=2*A
            counts['completeOrSpecifiedReducedWordArithmeticCertificates']+=1
        # ALL small ordinary retained entries; same actual pass history.
        selected=words if len(words)<=80 else tuple(words[i] for i in range(0,len(words),max(1,len(words)//60)))
        for N in range(1,8):
            entries=[x for x in permutations(range(N)) if held(x,gens)]
            for word in selected:
                cert=record_hole_acquisition_budget(gens,word)
                for x in entries:
                    out,W,C,R,rows=run(x,word,gens)
                    assert R<=cert['allLengthRecordBudget']<=cert['coarseRecordBudget']
                    for actual,arith in zip(rows,cert['steps']):
                        assert actual['R']<=min(N,arith['firstReturnMultiple'])
                        assert all(i<arith['firstReturnMultiple'] for i in actual['recordSites'])
                        counts['actualRetainedPrefixRecordCutoffs']+=1
                    counts['completeSmallOrdinaryWholeWordRecordBudgets']+=1
                    if word and word[-1]==1:assert out==tuple(range(N))
        certs.append(dict(generators=gens,reducedWordsTested=len(words)))
    # Longer actual same-entry sources are linear extensions of the held
    # position DAG; choices randomized only for additional diagnostics.
    for _ in range(180):
        gens=rng.choice(families);N=rng.randrange(8,161)
        x=[None]*N;remaining=set(range(N))
        for key in range(N):
            available=[i for i in remaining if all(i-g<0 or x[i-g] is not None for g in gens)]
            i=rng.choice(available);x[i]=key;remaining.remove(i)
        old=tuple(gens);word=[];s=closure(old,1000)
        while not s[1]:
            holes=[h for h in range(1,len(s)) if not s[h]]
            g=rng.choice(holes);word.append(g);old=old+(g,);s=closure(old,1000)
        cert=record_hole_acquisition_budget(gens,word)
        out,W,C,R,rows=run(x,word,gens)
        assert out==tuple(range(N)) and R<=cert['allLengthRecordBudget']
        counts['largerSameEntryActualHistoryDiagnostics']+=1
    # Exact cycle dual+tight cycle versus independent finite raw rank paths.
    # Includes nonterminal prefixes and g>=N; joint maxima are on ONE path.
    cases=[((2,3),()),((2,3),(1,)),((3,4),(5,)),((3,4),(2,1)),
           ((3,4),(5,2,1)),((4,5),(6,3,1)),((4,5),(7,6,3,1)),
           ((4,5),(3,2,1)),((3,5,7),(4,2,1))]
    for gens,word in cases:
        arithmetic=record_hole_acquisition_budget(gens,word);assert arithmetic['status']=='exact'
        graph=build_anchored_rank_transfer(gens,word);cert=certify_cycle_price(graph)
        assert cert['status']=='exact';rho=Fraction(cert['mean'])
        A=arithmetic['initialFirstHoleMoment'];P=arithmetic['allLengthRecordBudget']
        for N in range(1,37):
            maxima,states=raw_joint_max(N,gens,word)
            counts['independentRawJointRankPathStates']+=states
            for B,(alpha,beta) in zip(maxima,WEIGHTS):
                pi=(alpha+beta)*rho+beta*len(word)
                assert B<=N*pi<=B+(alpha+beta)*A+beta*P
                window=whole_word_joint_window(N,B,A,arithmetic['acquiredHoleMoment'],
                                               move_weight=alpha,comparison_weight=beta)
                assert window['priceLower']<=pi<=window['priceUpper']
                counts['independentFiniteSamePathJointSpectralWindows']+=1
            if N<=7:
                brute=[-1]*len(WEIGHTS)
                for x in permutations(range(N)):
                    if not held(x,gens):continue
                    _,W,C,_,_=run(x,word,gens)
                    brute=[max(b,alpha*W+beta*C) for b,(alpha,beta) in zip(brute,WEIGHTS)]
                assert tuple(brute)==maxima
                counts['rawJointDPVersusAllOrdinaryInputMaxima']+=1
    # ALL canonical words (including those redundant after acquisition)
    # are covered by pointwise reduction; no unexplored optimizer branch.
    for q in (2,3,4):
        gens=(q,q+1);opt=canonical_suffix_optimum(gens);assert opt['status']=='exact'
        reduced_prices={}
        for row in opt['rows']:
            word=[];old=gens;s=closure(old,1000)
            for g in row['word']:
                if not s[g]:word.append(g);old=old+(g,);s=closure(old,1000)
            word=tuple(word)
            if word not in reduced_prices:
                graph=build_anchored_rank_transfer(gens,word);cc=certify_cycle_price(graph)
                assert cc['status']=='exact';reduced_prices[word]=Fraction(cc['mean'])
            assert reduced_prices[word]==Fraction(row['movePrice'])
            counts['allCanonicalWordsPointwiseAcquisitionReductions']+=1
        A=record_hole_acquisition_budget(gens,(1,))['initialFirstHoleMoment']
        leading=[min((alpha+beta)*r+beta*len(w) for w,r in reduced_prices.items()) for alpha,beta in WEIGHTS]
        assert leading[1]==Fraction(opt['minimumComparisonPrice'])
        for N in (2,4,6,8,12):
            best=[None]*len(WEIGHTS)
            for word in reduced_prices:
                vals,states=raw_joint_max(N,gens,word)
                best=[v if b is None else min(v,b) for b,v in zip(best,vals)]
            for B,pi,(alpha,beta) in zip(best,leading,WEIGHTS):
                assert B<=N*pi<=B+(alpha+3*beta)*A
                counts['allWordFiniteConditionalSameInputJointOptimumWindows']+=1
        samples.append(dict(q=q,allCanonicalWords=len(opt['rows']),
                            reducedWords=len(reduced_prices),jointPrices=list(map(str,leading))))
    for q in list(range(2,1001))+[10**6,10**12]:
        A=q*(q-1)*(q*q-1)//6;c=q*(q-1);n=3*A+2*c
        assert n>=q and 3*A<n and n>=2*c
        counts['allParameterUnitFactorComparisonReverseSizes']+=1
    # Sharp record factor2 and the required raw-word rejection boundary.
    _,W,C,R,_=run((1,0),(1,),(2,3));assert (W,C,R)==(1,1,2)
    assert record_hole_acquisition_budget((2,3),(1,1))['status']=='NOT_REDUCED'
    assert record_hole_acquisition_budget((1,),(1,))['status']=='NOT_REDUCED'
    assert record_hole_acquisition_budget((100003,100004),(),max_modulus=100)['status']=='UNKNOWN'
    for t in (1,2,10,100,1000):
        _,W,C,R,_=run(tuple(range(7)),(1,)*t)
        assert R==t and C==t*6 and t*7-C==t
        counts['rawRepeatCounterexamplesAndSharpBoundaryChecks']+=1
    audit=dict(section=443,leanVerified=False,
               scope='Actual reduced-word disjoint hole acquisition pays prefix-MIN records; uniform finite comparison and SAME-input joint spectral windows; no solved optimal asymptotic',
               counts=dict(counts),families=certs,conditionalOptima=samples)
    (ROOT/'scratch-root-record-hole-comparison-window-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
