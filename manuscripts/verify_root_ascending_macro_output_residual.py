"""Independent literal output laws/residual bounds on original INPUTS.

No earlier driver or algorithm imported. Includes actual per-gate
internal-inversion changes, exact rank-span expectations, binary bridge
counts, same-input checkpoints and real gap1 completion records.
Writes only437audit.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations,permutations
from math import comb,ceil,isqrt
from pathlib import Path
from random import Random
import json

ROOT=Path(__file__).resolve().parent


def inv(a):
    return sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))


def internal(a):
    H=len(a)//2;b=(len(a)+1)//2
    return inv(a[:H])+inv(a[b:])


def run(x,collect=True):
    a=list(x);N=len(a);H=N//2;b=(N+1)//2;W=C=0
    participants=sorted(x[:H]+x[b:]);rank={v:i for i,v in enumerate(participants)}
    stages=[tuple(a)];records=[]
    for d in range(H):
        for i in range(H-d):
            j=b+i+d;A=a[i];B=a[j]
            # Each chain has2 slots, literal standard insertion step.
            C+=1;success=A>B
            if success:
                old=internal(a) if collect else None
                a[j]=A;a[i]=B;W+=1
                delta=internal(a)-old if collect else None
                span=rank[A]-rank[B]
                if collect:assert abs(delta)<=span-1
            else:delta=0;span=1
            if collect:records.append((d,i,success,span-1,delta))
        stages.append(tuple(a))
    return tuple(a),W,C,stages,records


def insertion1(x):
    a=list(x);W=C=0
    for i in range(1,len(a)):
        key=a[i];j=i
        while j:
            C+=1
            if a[j-1]<key:break
            a[j]=a[j-1];j-=1;W+=1
        a[j]=key
    return tuple(a),W,C


def cmean(H):return Fraction(4**(H-1),comb(2*H,H))-Fraction(1,2)
def err(H,M):return 2*H*(M-1)+Fraction(H*H,2*(2*M+1))
def tail(H,M):return sum((Fraction((H-d)*(H-d-1),(2*d+1)*(2*d+3)) for d in range(M,H)),Fraction(0))


def main():
    counts=Counter();rng=Random(437);laws=[];means=[]
    # Complete median-threshold output masks independently give the
    # uniform pushforward count, including reflection at every height.
    for H in range(1,10):
        histogram=Counter();den=comb(2*H,H)
        for positions in combinations(range(2*H),H):
            B=set(positions);a=[int(i not in B) for i in range(2*H)]
            # Use literal binary compare-exchanges and count final mask.
            for d in range(H):
                for i in range(H-d):
                    j=H+i+d
                    if a[i]>a[j]:a[i],a[j]=a[j],a[i]
            c=sum(a[:H]);histogram[c]+=1
            balance=0;minimum=0
            for i in range(H):
                balance+=int(i not in B)-int(H+i in B)
                minimum=min(minimum,balance)
            assert c==-minimum and c==sum(v==0 for v in a[H:])
            counts['completeMedianOutputBridgeHistories']+=1
        for k in range(1,H//2+2):
            actual=sum(v for c,v in histogram.items() if c>=k)
            expected=comb(2*H,H-2*k) if 2*k<=H else 0
            assert actual==expected
            counts['exactReflectionTailCounts']+=1
        assert Fraction(sum(c*v for c,v in histogram.items()),den)==cmean(H)
        laws.append(dict(H=H,histogram=dict(histogram),mean=str(cmean(H))))
    # Ordinary INPUT enumeration reprices every real gate and residual.
    for N in range(2,9):
        H=N//2;b=(N+1)//2;den=1
        from math import factorial
        den=factorial(N)
        sumI=sumJ=sumC=sumW=0;spans=Counter();prefixJ=[0]*(H+1)
        drifts=[0]*(H+1);valid_inversions=Counter();valid_pairs=Counter()
        for x in permutations(range(N)):
            y,W,C,stages,records=run(x)
            I=inv(y);J=internal(y);sumI+=I;sumJ+=J;sumW+=W
            c=sum(v>=H for v in [sorted(x[:H]+x[b:]).index(t) for t in y[:H]])
            cross=sum(y[i]>y[b+j] for i in range(H) for j in range(H))
            assert cross<=2*H*c
            z,w1,c1=insertion1(y)
            assert z==tuple(range(N)) and w1==I and I<=c1<=I+N-1
            assert C==H*(H+1)//2;sumC+=C+c1
            for M in range(1,H+1):
                P=stages[M];prefixJ[M]+=internal(P);drifts[M]+=abs(J-internal(P))
                # Every guaranteed disjoint causal pair is separately
                # unbiased; counts measured on the original input law.
                for left in (True,False):
                    inds=range(0,H-M+1) if left else range(M-1,H)
                    offset=0 if left else b
                    for i in inds:
                        for j in inds:
                            if j-i<M:continue
                            key=(M,left,i,j)
                            valid_pairs[key]+=1;valid_inversions[key]+=P[offset+i]>P[offset+j]
                if N%2==0:
                    assert inv(P)>=internal(P)
            for d,i,success,span,delta in records:
                spans[(d,i)]+=int(success)*span
                counts['literalGateInternalDriftBounds']+=1
            counts['completeOriginalInputResidualHistories']+=1
        for key,n in valid_pairs.items():
            assert 2*valid_inversions[key]==n
            counts['completeDisjointConeHalfInversionProbabilities']+=1
        for d,i in spans:
            expected=Fraction((2*H-2*d-2),2*(2*d+1)*(2*d+3))
            assert Fraction(spans[(d,i)],den)==expected
            counts['exactActualGateWeightedRankSpanMeans']+=1
        for M in range(1,H+1):
            assert abs(Fraction(prefixJ[M],den)-Fraction(H*(H-1),2))<=2*H*(M-1)
            assert Fraction(drifts[M],den)<=tail(H,M)<=Fraction(H*H,2*(2*M+1))
            assert abs(Fraction(sumJ,den)-Fraction(H*(H-1),2))<=err(H,M)
            extra=2*H if N%2 else 0
            assert Fraction(sumI,den)>=Fraction(H*(H-1),2)-err(H,M)
            assert Fraction(sumI,den)<=Fraction(H*(H-1),2)+err(H,M)+2*H*cmean(H)+extra
            counts['completeFinitePrefixTailResidualMeanBounds']+=1
        means.append(dict(N=N,macroMeanMoves=str(Fraction(sumW,den)),
                          residualInversions=str(Fraction(sumI,den)),
                          internalInversions=str(Fraction(sumJ,den)),
                          fullMeanComparisons=str(Fraction(sumC,den))))
    # Larger real numeric inputs check actual drift and completion,
    # without claiming sample averages prove exact probabilities.
    for N in (12,21,32,65,100,191,256):
        H=N//2;b=(N+1)//2
        for _ in range(15):
            x=list(range(N));rng.shuffle(x)
            y,W,C,stages,_=run(x,collect=False)
            participants=sorted(x[:H]+x[b:]);rank={v:i for i,v in enumerate(participants)}
            c=sum(rank[v]>=H for v in y[:H])
            assert sum(y[i]>y[b+j] for i in range(H) for j in range(H))<=2*H*c
            z,w1,c1=insertion1(y)
            assert z==tuple(range(N)) and w1==inv(y) and w1<=c1<=w1+N-1
            counts['largerActualOutputAndCompletionHistories']+=1
    for H in range(1,1001):
        exact=sum((Fraction(comb(2*H,H-2*k),comb(2*H,H)) for k in range(1,H//2+1)),Fraction(0))
        assert exact==cmean(H)
        assert (2*exact+1)**2<=H
        M=isqrt(H)
        if M*M<H:M+=1
        assert tail(H,M)<=Fraction(H*H,2*(2*M+1))
        counts['exactAllSizeBridgeMeanAndDriftSumChecks']+=1
    audit=dict(section=437,leanVerified=False,
               randomness='Original uniform INPUT, fixed ascending macro; actual output law retained',
               scope='Exact median bridge distribution and quadratic residual inversion mean; excludes direct1 completion, not arbitrary schedules',
               counts=dict(counts),medianLaws=laws,finiteExactMeans=means)
    (ROOT/'scratch-root-ascending-macro-output-residual-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=437,counts=dict(counts)),ensure_ascii=False))


if __name__=='__main__':main()
