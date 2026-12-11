"""Independent literal insertion, binary matching and Catalan INPUT audit.

No earlier verifier/algorithm imported. Exact enumeration and rational
identities test the new all-size causal/stack/count proof, not fitting.
Writes only436audit.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations,permutations
from math import comb,factorial
from pathlib import Path
from random import Random
import json

ROOT=Path(__file__).resolve().parent


def macro(x,colors=None):
    N=len(x);H=N//2;b=(N+1)//2;a=list(x);W=C=0;events={};before={}
    if colors is None:colors=H
    for g in range(b,b+colors):
        # Full standard insertion, not merely a direct comparator call.
        for i in range(g,N):
            key=a[i];j=i;before[(i-g,i-b)]=(a[i-g],key)
            success=False
            while j>=g:
                C+=1
                if a[j-g]<=key:break
                a[j]=a[j-g];j-=g;W+=1;success=True
            a[j]=key;events[(i-g,i-b)]=success
    return tuple(a),W,C,events,before


def binary_matching(code):
    H=len(code)//2;a=list(code);edges=set()
    for d in range(H):
        for i in range(H-d):
            j=H+i+d
            if a[i]>a[j]:a[i],a[j]=a[j],a[i];edges.add((i,i+d))
    return edges


def stack_matching(code):
    H=len(code)//2;stack=[];edges=set()
    for i in range(H):
        if code[i]==1:stack.append(i)
        if code[H+i]==0 and stack:edges.add((stack.pop(),i))
    return edges


def catalan(m):return comb(2*m,m)//(m+1)


def exact_mean(H):
    odd=sum((Fraction(1,2*k-1) for k in range(1,H+1)),Fraction(0))
    return Fraction(2*H+1,4)*odd-Fraction(H,4)


def main():
    counts=Counter();rng=Random(436);means=[]
    for H in range(1,9):
        for mask in range(1<<(2*H)):
            code=tuple((mask>>i)&1 for i in range(2*H))
            actual=binary_matching(code);stack=stack_matching(code)
            assert actual==stack
            counts['completeBinaryStackMatchingHistories']+=1
        n=H;success=0
        for low in combinations(range(2*n),n):
            B=set(low);code=tuple(int(i not in B) for i in range(2*n))
            edge=(0,n-1)
            matched=edge in binary_matching(code)
            # Separate direct balanced-word criterion and two-color
            # Motzkin counting, with endpoint activity retained.
            balance=0;valid=code[0]==1 and code[-1]==0
            for i in range(1,2*n-1):
                # Interleaved interior starts R0, then L1,R1,...Llast.
                if i%2:pos=n+i//2
                else:pos=i//2
                if pos<n and code[pos]==1:balance+=1
                if pos>=n and code[pos]==0:balance-=1
                if balance<0:valid=False
            valid=valid and balance==0
            assert matched==valid
            success+=matched
            counts['completeMedianThresholdOuterMatchCriteria']+=1
        assert success==catalan(n-1)
        assert Fraction(success,comb(2*n,n))==Fraction(1,2*(2*n-1))
        counts['completeCatalanGateCounts']+=1
    # Numeric original INPUT enumeration independently measures every
    # gate, not binary rank-span-weighted swaps.
    for N in range(2,9):
        H=N//2;b=(N+1)//2;hits=Counter();totalW=0
        for x in permutations(range(N)):
            y,W,C,events,before=macro(x);totalW+=W
            assert C==H*(H+1)//2
            for (i,j),success in events.items():
                hits[(i,j)]+=success
                a=x[i:j+1]+x[b+i:b+j+1]
                local,_,_,local_events,local_before=macro(a)
                n=j-i+1
                assert before[(i,j)]==local_before[(0,n-1)]
                assert success==local_events[(0,n-1)]
                if success:
                    A,B=before[(i,j)];order=sorted(a)
                    assert A==order[n] and B==order[n-1]
                    counts['numericSwappedLocalMedianPairs']+=1
                counts['completeNumericCausalGateChecks']+=1
            counts['completeUniformInputPermutations']+=1
        for (i,j),v in hits.items():
            assert Fraction(v,factorial(N))==Fraction(1,2*(2*(j-i)+1))
            counts['completeNumericGateProbabilityIdentities']+=1
        for M in range(1,H+1):
            expected=sum((Fraction(H-d,2*(2*d+1)) for d in range(M)),Fraction(0))
            measured=Fraction(sum(v for (i,j),v in hits.items() if j-i<M),factorial(N))
            odd=sum((Fraction(1,2*k-1) for k in range(1,M+1)),Fraction(0))
            assert measured==expected==Fraction(2*H+1,4)*odd-Fraction(M,4)
            counts['exactPaidPrefixMeanIdentities']+=1
        mean=Fraction(totalW,factorial(N));assert mean==exact_mean(H)
        means.append(dict(N=N,H=H,mean=str(mean),comparisons=H*(H+1)//2))
        counts['completeNumericInputMeanIdentities']+=1
    # Larger causal dependencies remain literal ordinary numeric words.
    for N in (11,16,21,32,47,64):
        H=N//2;b=(N+1)//2
        for _ in range(30):
            x=list(range(N));rng.shuffle(x)
            _,W,C,events,before=macro(x)
            assert C==H*(H+1)//2
            M=rng.randrange(1,H+1)
            _,wp,cp,ep,_=macro(x,colors=M)
            assert wp==sum(v for (i,j),v in events.items() if j-i<M)
            assert ep=={k:v for k,v in events.items() if k[1]-k[0]<M}
            assert cp==M*H-M*(M-1)//2
            counts['literalSameOriginalPaidPrefixHistories']+=1
            for i,j in events:
                a=x[i:j+1]+x[b+i:b+j+1];n=j-i+1
                _,_,_,ev,bf=macro(a)
                assert before[(i,j)]==bf[(0,n-1)] and events[(i,j)]==ev[(0,n-1)]
                if events[(i,j)]:
                    A,B=before[(i,j)];order=sorted(a)
                    assert (A,B)==(order[n],order[n-1])
                counts['largerNumericCausalAndMedianGateChecks']+=1
    for H in range(1,1001):
        literal=sum((Fraction(H-d,2*(2*d+1)) for d in range(H)),Fraction(0))
        assert literal==exact_mean(H)
        counts['exactRationalMeanSumIdentities']+=1
    # Exact two-colored Motzkin recurrence, independent of bit masks.
    f=[1]
    for m in range(1,101):
        f.append(2*f[m-1]+sum(f[r]*f[m-2-r] for r in range(m-1)))
        assert f[m]==catalan(m+1)
        counts['twoColorMotzkinCatalanRecurrences']+=1
    audit=dict(section=436,leanVerified=False,
               randomness='Uniform original INPUT permutation; WORD fixed ascending macro',
               scope='Exact all-N nonterminal band moves, deterministic quadratic scans; no expected TOTAL upper',
               counts=dict(counts),exactMeans=means)
    (ROOT/'scratch-root-ascending-macro-uniform-input-catalan-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=436,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
