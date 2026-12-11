"""Independent literal atom band/full-word recurrence and risk audit.

No old atom kernel/constructor/verifier imported. Exact fractions.
"""
from pathlib import Path
from fractions import Fraction
from itertools import permutations,product
from math import factorial
import random
import json


def atom(h):return list(range(1,2*h,2))+list(range(0,2*h,2))


def directsum(hs,singletons=0):
    out=[]
    for h in hs:
        base=len(out);out.extend(base+v for v in atom(h))
    out.extend(range(len(out),len(out)+singletons))
    return out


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


def recurrence(m,maxh):
    T=[Fraction(0) for _ in range(maxh+1)]
    for h in range(m,maxh+1):
        total=Fraction(0)
        for g in range(m,h+1):
            v=2*g-h-1
            total+=g+(T[v] if v>=m else 0)
        T[h]=total/(h-m+1)
        assert T[h]<=2*h
    return T


def bands(N):
    out=[];m=1
    while m<N:
        out.append(list(range(m,min(2*m,N))));m*=2
    return out[::-1]


def run(x,word):
    cur=x;W=C=0
    for g in word:
        cur,w,c=insertion(cur,g);W+=w;C+=c
    return cur,W,C


def main():
    band_histories=band_passes=recurrences=fullhistories=fullpasses=0
    for m in range(1,8):
        T=recurrence(m,2*m-1)
        for h in range(m,2*m):
            total=count=0
            for order in permutations(range(m,2*m)):
                cur=atom(h);W=0
                for g in order:
                    cur,w,c=insertion(cur,g);W+=w;band_passes+=1
                total+=W;count+=1;band_histories+=1
            assert Fraction(total,count)==T[h];recurrences+=1

    rows=[]
    for N in range(2,10):
        hs=[N//2];x=directsum(hs,N%2);H=sum(hs)
        bandlist=bands(N);denom=product_count=1
        for band in bandlist:denom*=factorial(len(band))
        Wsum=0;count=0;descW=None
        for choices in product(*(list(permutations(b)) for b in bandlist)):
            word=[g for choice in choices for g in choice]
            cur,W,C=run(x,word);assert cur==list(range(N))
            assert C>=N*(N-1)//2
            Wsum+=W;count+=1;fullhistories+=1;fullpasses+=len(word)
            if word==list(range(N-1,0,-1)):descW=W
        assert count==denom and descW==H*(H+1)//2
        mean=Fraction(Wsum,count)
        bound=2*H*H.bit_length()
        assert mean<=bound
        rows.append(dict(N=N,halfMass=H,wordCount=count,exactWordMeanMoves=str(mean),
                         provedExpectedUpper=bound,descendingMoves=descW,
                         descendingEventProbability=str(Fraction(1,denom))))

    rng=random.Random(386061);samples=moves=comparisons=passes=0;deterministic=0
    for trial in range(64):
        hs=[rng.randrange(1,33) for _ in range(rng.randrange(1,7))]
        x=directsum(hs,rng.randrange(8));N=len(x)
        word=[]
        for band in bands(N):
            rng.shuffle(band);word.extend(band)
        cur,W,C=run(x,word)
        assert cur==list(range(N)) and C>=N*(N-1)//2
        moves+=W;comparisons+=C;passes+=len(word);samples+=1
        firstminimum=[]
        for band in bands(N):firstminimum.extend([band[0]]+band[1:])
        cur,Wdet,Cdet=run(x,firstminimum);H=sum(hs)
        assert cur==list(range(N)) and Wdet<=H*H.bit_length()
        deterministic+=1
        # Each random history is paid exactly. No per-history bound(3),
        # which is an EXPECTATION, is claimed for these random samples.
    recurrence_laws=0;risk=0
    for m in [1,2,4,8,16,32,64,128,256]:
        T=recurrence(m,2*m-1);recurrence_laws+=m
    ascending_counterexamples=ascending_moves=0
    for H in [1,2,4,8,16,32,64,128]:
        N=2*H;x=list(range(N-1,0,-2))+list(range(N-2,-1,-2))
        W=0
        for j in range(H):
            x,w,c=insertion(x,H+j);assert w==H-j;W+=w
        assert W==H*(H+1)//2
        ascending_counterexamples+=1;ascending_moves+=W
    for H in range(1,129):
        N=2*H;bs=bands(N);denom=1
        for b in bs:denom*=factorial(len(b))
        assert factorial(N-1)%denom==0
        x=atom(H);cur,W,C=run(x,list(range(N-1,0,-1)))
        assert cur==list(range(N)) and W==H*(H+1)//2
        # Integer version of positive event contribution at exp(lambda)=2:
        # E 2^W >= 2^Wdesc / denominator. Do not numerically exponentiate.
        assert W>=H and denom<=factorial(N-1)
        risk+=1
    audit=dict(scope='Random full-support band expectation on CLOSED187 atoms only; '
                     'untruncated word-law moment boundary. No all-input/average-input upper.',
               leanVerified=False,allBandPermutationHistories=band_histories,
               actualBandPasses=band_passes,exactBandRecurrenceCases=recurrences,
               completeSmallFullWordHistories=fullhistories,smallFullWordPasses=fullpasses,
               extraExactRecurrenceLaws=recurrence_laws,
               wholeDescendingRiskEventChecks=risk,
               sampledDirectSumActualHistories=samples,sampledActualPasses=passes,
               deterministicMinimumFirstWholeHistoryChecks=deterministic,
               generalInputAscendingTopBandCounterexamples=ascending_counterexamples,
               actualPaidAscendingPrefixMoves=ascending_moves,
               sampledActualMoves=moves,sampledActualComparisons=comparisons,rows=rows)
    Path('scratch-root-random-dyadic-full-word-atom-history-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
