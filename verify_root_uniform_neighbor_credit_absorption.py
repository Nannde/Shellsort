"""NEW all-q inventory/actual-history/explicit residual audit for435.

No frozen verifier imported. Reuses304/287 as proved input theorems;
literal finite checks independently test new arithmetic/combination and
the invalid cross-suffix accumulation, not an extrapolated asymptotic.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from random import Random
import json

from scratch_root_binary_abel_rank_gauge import consecutive_cubic_smaller_dual

ROOT=Path(__file__).resolve().parent


def insertion(x,word):
    a=list(x);W=C=0;charges=[0]*len(a)
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;charges[key]+=1
            a[j]=key
    return tuple(a),W,C,charges


def held(x,gaps):
    return all(x[i]<x[i+g] for g in gaps for i in range(len(x)-g))


def closure(gens,limit):
    a=[False]*(limit+1);a[0]=True
    for i in range(1,limit+1):a[i]=any(i>=g and a[i-g] for g in gens)
    return a


def B(q):return Fraction(q*q//4,2)
def L(k):return Fraction(k*k-1,6)
def E(q):return B(q)-L(q-1)


def random_entry(N,gens,rng):
    todo=set(range(N));done=set();x=[None]*N
    for key in range(N):
        avail=[i for i in todo if all(i-h<0 or i-h in done for h in gens)]
        i=rng.choice(avail);todo.remove(i);done.add(i);x[i]=key
    return tuple(x)


def check_actual(x,q,counts):
    N=len(x);g=q-1;k=q-1
    assert held(x,(q,q+1))
    y,w,c,acq=insertion(x,(g,));z,w1,c1,tail=insertion(y,(1,))
    assert held(y,(q-1,q,q+1)) and z==tuple(range(N))
    assert w<=Fraction(N*(q//2),2)
    assert w1<=Fraction(N*((q-1)**2//4),2)
    assert w+w1<=N*B(q)
    assert c+c1<=N*B(q)+max(0,N-g)+max(0,N-1)
    counts['actualSameInputTwoStageUniformBounds']+=1
    return y,w+w1,acq,tail


def main():
    counts=Counter();rng=Random(435)
    for q in range(3,201):
        c=q*(q-1);S=closure((q,q+1),2*c)
        T=closure((q-1,q,q+1),2*c)
        missing=[ell for ell in range(1,2*q+1) if not S[ell*(q-1)]]
        assert missing==list(range(1,q//2+1))
        assert all(S[n] for n in range(c,2*c+1))
        assert sum(not v for v in T[1:])==(q-1)**2//4
        assert all(T[n] for n in range(c,2*c+1))
        k=q-1
        for r in range(k):
            actual=next(n for n in range(r,len(T),k) if T[n])
            assert actual==k*((r+1)//2)+r
            counts['independentIntervalAperyRepresentatives']+=1
        assert B(q)==Fraction(q//2+((q-1)**2//4),2)
        assert E(q)==Fraction(-q*q+8*q-3*(q%2),24)
        assert B(q)<L(q) and B(q)/L(q)<=Fraction(4,5)
        if q>=6:assert B(q)+2<L(q)+1
        if q>=9:assert E(q)<0
        counts['completeGrowingParameterInventoryAndCreditFormulas']+=1
    # Complete ordinary entrances, without selecting favorable rank paths.
    for q in range(3,9):
        for N in range(2,9):
            for x in permutations(range(N)):
                if held(x,(q,q+1)):
                    check_actual(x,q,counts)
                    counts['completeSmallOrdinaryEntrances']+=1
    for q in (3,4,5,7,8,9,12,16,24,32,48,64):
        for N in (2*q,5*q+1,13*q+3):
            for _ in range(4):
                x=random_entry(N,(q,q+1),rng)
                check_actual(x,q,counts)
                counts['largerActualGrowingParameterHistories']+=1
    # Actual rank thresholds of the numerical OUTPUT, not a new image input.
    for q in range(3,11):
        k=q-1;lam=L(k)
        for _ in range(8):
            N=3*q+1;x=random_entry(N,(q,q+1),rng)
            y,W,acq,tail=check_actual(x,q,counts)
            Bmask=set();H0=consecutive_cubic_smaller_dual(Bmask,k)['potential']
            Hprev=H0;totalR=Fraction(0)
            for key in range(N):
                Bmask.add(y.index(key))
                Hnew=consecutive_cubic_smaller_dual(Bmask,k)['potential']
                D=lam+Hnew-Hprev-tail[key]
                assert D>=0
                totalR+=acq[key]-D;Hprev=Hnew
                counts['actualExplicitCubicInheritedDeficitEdges']+=1
            assert Hprev==H0
            assert totalR==W-lam*N<=E(q)*N
            counts['finiteExplicitAllParameterSignedOccupationBounds']+=1
    # Failure of mixing different remaining-suffix deficits is an actual
    # positive-cost retained history, not merely a formal negative number.
    failed=[]
    for q in (12,13,16,24,32,48,64):
        bogus=L(2)+sum((E(r) for r in range(3,q+1)),Fraction(0))
        assert bogus<0
        h=q//2
        local=list(range(h,q))+list(range(h))
        x=tuple(local+[q+v for v in local])
        assert held(x,(q,q+1))
        y,W,C,_=insertion(x,tuple(range(q-1,0,-1)))
        assert y==tuple(range(2*q)) and W==2*(q*q//4)>0
        assert W>bogus*len(x)
        failed.append(dict(q=q,bogusAccumulatedPrice=str(bogus),N=len(x),actualMoves=W))
        counts['actualFalseCompositionCounterexamples']+=1
    assert failed[0]==dict(q=12,bogusAccumulatedPrice='-2',N=24,actualMoves=72)
    result=dict(section=435,leanVerified=False,
                scope='Uniform conditional one-connector-to1 explicit credit bound, not arbitrary suffix composition/global asymptotics',
                reusedTheorems=['304 half-hole inversion bound','287 all-arity cubic and sharp final1 density','433/434 exact signed retraction/gauge'],
                counts=dict(counts),invalidCompositionWitnesses=failed)
    (ROOT/'scratch-root-uniform-neighbor-credit-absorption-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=435,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
