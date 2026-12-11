"""Independent rational-grid source and lcm growth audit.

No old verifier/kernel/constructor/laboratory imports. Writes its own audit.
All-size proofs are analytic; literal tests are separately scoped.
"""
from pathlib import Path
from fractions import Fraction
from math import lcm, comb, gcd
import json
import random
import itertools


def midpoint(h,k,r):
    lo=h+r*h//(2*k);hi=h+(r+1)*h//(2*k)
    return (lo+hi-1)//2


def inv(x):
    if len(x)<2:return list(x),0
    mid=len(x)//2;l,L=inv(x[:mid]);r,R=inv(x[mid:])
    out=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;total+=len(l)-i
    return out+l[i:]+r[j:],total


def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    assert C>=len(a)-g
    return a,W,C


def main():
    rounding=divisibility=parameter=admissions=meanchecks=0
    for k in range(1,41):
        for h in range(2*k,2*k+80):
            gaps=[]
            for r in range(2*k):
                g=midpoint(h,k,r)
                ideal=Fraction(h*(4*k+2*r+1),4*k)
                assert 0<ideal-g<2
                assert h+r*h//(2*k)<=g<h+(r+1)*h//(2*k)
                gaps.append(g);rounding+=1
            assert len(set(gaps))==2*k

    M=[1,1]
    for n in range(2,2049):M.append(lcm(M[-1],n))
    for n in range(3,2049):
        m=(n+1)//2;ratio=M[n]//M[m]
        assert M[n]%M[m]==0 and comb(n,n//2)%ratio==0
        assert M[n]<=2**n*M[m] and n+3*m<=3*n
        assert M[n]<=8**n
        divisibility+=1

    for K in [8,9,16,32,64]:
        R=2**K
        for J in range(4,66,2):
            j=J//2;d=R**j;N=d*d;t=4*lcm(*range(j,J-1));T=d//(2*t)
            assert t<=2**(3*J-4)
            assert d//gcd(t,d)>=d//t>=256 and T>=32
            assert 4*t*T>=d and d*T<=N
            assert (K//2-3)*J+4>=J+4
            parameter+=1
            for k in range(j,J-1):
                h=R**k
                for r in range(2*k):
                    g=midpoint(h,k,r)
                    ideal=Fraction(h*(4*k+2*r+1),4*k)
                    assert 0<ideal-g<2 and (ideal*t/d).denominator==1
                    phase=t*g%d;phase=min(phase,d-phase)
                    assert phase<2*t
                    assert T*phase<d and (g-1)//d>=1
                    assert (T*phase+d-1)//d<=(g-1)//d
                    admissions+=1

    # Small literal permutations independently check the elementary first-
    # pass expectation. This is a known baseline, not an average solution.
    for N in range(2,8):
        totals=[0]*N;count=0
        for x in itertools.permutations(range(N)):
            for g in range(1,N):
                _,W,C=insertion(x,g);totals[g]+=W
            count+=1
        for g in range(1,N):
            lengths=[(N-1-r)//g+1 for r in range(g)]
            expected=Fraction(sum(m*(m-1)//2 for m in lengths),2)
            assert Fraction(totals[g],count)==expected
            assert expected>=Fraction(N*N,4*g)-Fraction(N,4)
            meanchecks+=1

    rng=random.Random(375061)
    rows=[];moves=comparisons=passes=inert=held=0
    for R,J,full in [(16,4,True),(24,4,False),(32,4,False)]:
        j=J//2;d=R**j;t=4*lcm(*range(j,J-1))
        T=d//t if full else d//(2*t)
        # The full R16,J4 case has exact midpoint error1, so the general
        # rational-grid lemma permits T=d/t. It is not a K>=8 giant test.
        epsilon=1 if full else 2
        N=R**J if full else d*T
        S={1}|{midpoint(R**k,k,r) for k in range(1,J-1) for r in range(2*k)}
        E={g for g in S if g>=d}
        assert d//gcd(t,d)>=16 and T>=32 and d*T<=N and T*t*epsilon<=d
        for k in range(j,J-1):
            for r in range(2*k):
                ideal=Fraction(R**k*(4*k+2*r+1),4*k)
                g=midpoint(R**k,k,r)
                assert (ideal*t/d).denominator==1 and ideal-g<=epsilon
        F=[T*min(t*r%d,d-t*r%d)//d for r in range(d)]
        raw=[i+d*F[i%d]-sum(F) for i in range(N)]
        assert len(set(raw))==N
        ranks={v:i for i,v in enumerate(sorted(raw))};x=[ranks[v] for v in raw]
        for g in E:assert all(x[i]<x[i+g] for i in range(N-g))
        _,I=inv(x);assert 8192*I>=N*d*T
        small=sorted(S-E-{1})
        middle=sorted(S-{1,small[0]});rng.shuffle(middle)
        word=[small[0]]+middle+[min(E),small[-1],1]
        cur=x;W=C=0
        for index,g in enumerate(word):
            cur,w,c=insertion(cur,g)
            if index==0:assert w>0
            if g in E:assert w==0;inert+=1
            for q in E:
                assert all(cur[i]<cur[i+q] for i in range(N-q));held+=1
            W+=w;C+=c;passes+=1
        assert cur==list(range(N)) and (2*d-3)*W>=I
        assert 8192*(2*d-3)*W>=N*d*T and C>=sum(N-g for g in word)
        moves+=W;comparisons+=C
        rows.append(dict(R=R,J=J,N=N,d=d,character=t,amplitude=T,
                         exactFullSupportLength=full,
                         scope='General rational-grid finite history; K>=8 giant sources not materialized',
                         word=word,inversions=I,moves=W,comparisons=C))

    audit=dict(scope='Spread-midpoint analytic grid resonance. Literal finite sources '
                     'and lcm/rounding arithmetic supplement unbounded proof; no mean upper.',
               leanVerified=False,rationalRoundingChecks=rounding,
               binomialLcmDivisibilityChecks=divisibility,
               largeSourceParameterChecks=parameter,largePhaseAdmissionChecks=admissions,
               exactFirstPassMeanChecks=meanchecks,wholeFiniteHistories=len(rows),
               actualPasses=passes,inertLargePasses=inert,heldLargeOrderChecks=held,
               actualMoves=moves,actualComparisons=comparisons,rows=rows)
    Path('scratch-root-spread-midpoint-grid-resonance-lower-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
