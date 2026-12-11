"""Independent closure/ordinary-insertion audit of exact dense occupation.

No old verifier drivers or algorithms imported. Reuses304 as a proved
input theorem; new all-size work is the quotient identity and safe
chronological all-N sum, not an inferred asymptotic from experiments.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from random import Random
import json

ROOT=Path(__file__).resolve().parent


def held(x,gaps):
    return all(x[i]<x[i+g] for g in gaps for i in range(len(x)-g))


def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C


def random_entry(N,m,w,rng):
    gaps=tuple(range(m,m+w+1));todo=set(range(N));done=set();x=[None]*N
    for key in range(N):
        avail=[i for i in todo if all(i-g<0 or i-g in done for g in gaps)]
        i=rng.choice(avail);todo.remove(i);done.add(i);x[i]=key
    return tuple(x)


def occupation(m,w):
    K=m+w-1
    return sum(K//s for s in range(w+1,K+1))


def audit_history(x,m,w,counts):
    N=len(x);M=m+w;a=tuple(x);totalW=totalC=paid=scan=0
    for r in range(m-1,0,-1):
        assert held(a,range(r+1,M+1))
        k=(M-1)//(M-r)
        cap=sum(len(range(z,N,r))*min(len(range(z,N,r))-1,k)
                for z in range(min(r,N)))//2
        b,W,C=insertion(a,r)
        assert W<=cap<=N*k//2
        assert C<=W+max(0,N-r)
        a=b;totalW+=W;totalC+=C;paid+=N*k//2;scan+=max(0,N-r)
        counts['actualFullPrefixRetainedIntervalPasses']+=1
    aa=min(m-1,N-1)
    assert scan==aa*N-aa*(aa+1)//2
    assert a==tuple(range(N))
    assert totalW<=paid<=Fraction(N*occupation(m,w),2)
    assert totalC<=paid+scan
    counts['sameOriginalWholeDenseSuffixBounds']+=1


def main():
    counts=Counter();rng=Random(438);tables=[]
    # Positive closure independently reconstructs all quotient holes.
    for M in range(3,75):
        for r in range(1,M-1):
            limit=r*(r+1)+2*M
            S=[False]*(limit+1);S[0]=True
            for n in range(1,limit+1):
                S[n]=any(n>=g and S[n-g] for g in range(r+1,M+1))
            holes=[ell for ell in range(1,limit//r+1) if not S[ell*r]]
            k=(M-1)//(M-r)
            assert holes==list(range(1,k+1))
            assert all(S[n] for n in range(r*(r+1),limit+1))
            counts['independentCompleteIntervalQuotients']+=1
            counts['literalPositiveClosureMemberships']+=len(S)
    for m in range(2,160):
        for w in (1,2,3,5,10,m//2,m,2*m):
            if w<1:continue
            K=m+w-1;F=occupation(m,w)
            dual=sum(max(0,K//ell-w) for ell in range(1,K//(w+1)+1))
            assert F==dual
            harmonic=sum((Fraction(1,s) for s in range(w+1,K+1)),Fraction(0))
            assert K*harmonic-(m-1)<=F<=K*harmonic
            counts['exactWholeTailHyperbolaAndHarmonicBounds']+=1
            if w==1:
                assert F==sum(m//s for s in range(1,m+1))-m
                counts['consecutiveAnchorDivisorOccupationIdentities']+=1
    # Complete all small ordinary entrances, including insufficient N
    # for some listed gaps and unequal actual residue-chain lengths.
    for N in range(2,9):
        for m,w in ((2,1),(3,1),(4,1),(4,2),(5,3),(8,1),(10,2)):
            for x in permutations(range(N)):
                if held(x,range(m,m+w+1)):
                    audit_history(x,m,w,counts)
                    counts['completeSmallOrdinaryIntervalEntrances']+=1
    for m,w in ((8,1),(16,1),(32,1),(64,1),(24,5),(40,17),(64,63),(5,20)):
        for N in (m-1,2*m+1,5*m+3):
            for _ in range(4):
                x=random_entry(N,m,w,rng)
                audit_history(x,m,w,counts)
                counts['growingArityAllLengthActualHistories']+=1
        tables.append(dict(m=m,w=w,occupation=occupation(m,w),
                           wholeMoveCoefficient=str(Fraction(occupation(m,w),2)),
                           passes=m-1))
    # Actual scale lift inside d physical residues, unequal chain sizes.
    for d,m,w,N in ((2,8,1,67),(3,8,2,101),(5,6,1,139),(7,9,4,283)):
        a=[None]*N
        for z in range(d):
            n=len(range(z,N,d));local=random_entry(n,m,w,rng)
            for j,v in enumerate(local):a[z+d*j]=d*v+z
        # Rank compression retains all physical orders in the lift.
        ranks={v:j for j,v in enumerate(sorted(a))};a=tuple(ranks[v] for v in a)
        assert held(a,tuple(d*h for h in range(m,m+w+1)))
        W=C=0
        for r in range(m-1,0,-1):
            a,wg,cg=insertion(a,d*r);W+=wg;C+=cg
        assert held(a,(d,))
        assert W<=Fraction(N*occupation(m,w),2)
        assert C<=Fraction(N*occupation(m,w),2)+sum(max(0,N-d*r) for r in range(1,m))
        counts['unequalResidueScaledWholeSuffixBounds']+=1
    audit=dict(section=438,leanVerified=False,
               scope='Specified whole dense suffix paid on one actual retained-interval history; not a matching global optimum',
               reusedTheorem='304 finite quotient half-hole inversion bound',
               counts=dict(counts),parameterTables=tables)
    (ROOT/'scratch-root-dense-interval-divisor-occupation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=438,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
