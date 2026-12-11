"""Exact unweighted two-threshold rank tails at a fixed physical lag.

Tests literal complete insertion against independent ordered-padded chain
counts; rank-node four-corner reconstruction and whole-word activated costs.
"""
from pathlib import Path
import itertools
import json
import random


def insert(x,q):
    y=x[:];W=0
    for i in range(q,len(x)):
        value,j=y[i],i
        while j>=q and y[j-q]>value:
            y[j]=y[j-q];j-=q;W+=1
        y[j]=value
    return y,W


def tail(x,L,u,v):
    return sum(x[i]<u and x[i-L]>=v for i in range(L,len(x)))


def loss(x,q,L,u,v):
    n=len(x);P=[0]*q;M=[0]*q
    def high(i):return 0 if i<0 else 1 if i>=n else int(x[i]>=v)
    def notlow(i):return 0 if i<0 else 1 if i>=n else int(x[i]>=u)
    for i in range(-L,n):
        d=high(i)-notlow(i+L)
        if d>0:P[i%q]+=1
        elif d<0:M[i%q]+=1
    return sum(min(p,m) for p,m in zip(P,M))


def nodes(lo,hi):
    if hi-lo<=1:return []
    mid=(lo+hi)//2
    return [(lo,mid,hi)]+nodes(lo,mid)+nodes(mid,hi)


def channel(x,L,J):
    lo,mid,hi=J
    return sum(mid<=x[i]<hi and lo<=x[i+L]<mid for i in range(max(0,len(x)-L)))


def four(x,L,J):
    lo,mid,hi=J
    return tail(x,L,mid,mid)-tail(x,L,lo,mid)-tail(x,L,mid,hi)+tail(x,L,lo,hi)


def output_height_tail(x,q,L,u,v):
    n=len(x)
    low=[sum(x[i]<u for i in range(r,n,q)) for r in range(q)]
    belowHigh=[sum(x[i]<v for i in range(r,n,q)) for r in range(q)]
    return sum(max(low[(r+L)%q]-(r+L)//q-belowHigh[r],0) for r in range(q))


def check(x,q):
    y,W=insert(x,q);n=len(x);rectangles=channels=0
    for L in range(1,n+1):
        for u in range(n+1):
            for v in range(u,n+1):
                old=tail(x,L,u,v);new=tail(y,L,u,v)
                assert new<=old and old-new==loss(x,q,L,u,v)
                assert new==output_height_tail(x,q,L,u,v)
                if L%q==0:assert new==0
                rectangles+=1
        for J in nodes(0,n):
            assert channel(x,L,J)==four(x,L,J)
            assert channel(y,L,J)==four(y,L,J)
            channels+=1
        I=sum(x[i]>x[i+L] for i in range(max(0,n-L)))
        assert I==sum(tail(x,L,b+1,b+1)-tail(x,L,b,b+1) for b in range(n-1))
    assert W==sum(four(x,L,J)-four(y,L,J)
                  for L in range(q,n,q) for J in nodes(0,n))
    return y,W,rectangles,channels


def main():
    passes=rectangles=channels=histories=activated=0
    # Exhaustive permutations small enough to compare every u,v and chain.
    for n in range(1,6):
        for x in itertools.permutations(range(n)):
            for q in range(1,n+2):
                y,W,r,c=check(list(x),q)
                passes+=1;rectangles+=r;channels+=c
    rng=random.Random(20261011337)
    for trial in range(200):
        n=rng.randrange(3,15);x=list(range(n));rng.shuffle(x)
        Q=[rng.randrange(1,n+3) for _ in range(rng.randrange(2,9))]+[1]
        total=proxy=0;seen=set()
        for q in Q:
            y,W,r,c=check(x,q)
            # Exact whole-word activated four-tail dissipation; gaps whose
            # multiple lag has been activated earlier must be entirely inert
            # on that lag, including their proper-node channels.
            for L in range(q,n,q):
                amount=sum(four(x,L,J)-four(y,L,J) for J in nodes(0,n))
                assert amount>=0
                if L in seen:assert amount==0
                seen.add(L);proxy+=amount;activated+=1
            x=y;total+=W;passes+=1;rectangles+=r;channels+=c
        assert total==proxy and x==list(range(n))
        histories+=1
    # Proper node monotonicity fails even though all four actual tails shrink.
    witness=None
    for n in range(3,8):
        if witness:break
        for x in itertools.permutations(range(n)):
            if witness:break
            for q in range(2,n):
                y,W=insert(list(x),q)
                for L in range(1,n):
                    for J in nodes(0,n):
                        if J==(0,n//2,n):continue
                        if channel(y,L,J)>channel(x,L,J):
                            lo,mid,hi=J
                            coords=[(mid,mid),(lo,mid),(mid,hi),(lo,hi)]
                            witness=dict(x=x,y=y,q=q,L=L,J=J,W=W,
                                         oldChannel=channel(x,L,J),newChannel=channel(y,L,J),
                                         tails=[dict(u=u,v=v,old=tail(x,L,u,v),new=tail(y,L,u,v)) for u,v in coords])
                            break
                    if witness:break
                if witness:break
    assert witness
    result=dict(literalPasses=passes,exactUnweightedTailCoordinates=rectangles,
                fourCornerNodeChecks=channels,wholeOriginalHistories=histories,
                activatedLagChecks=activated,properNodeBirth=witness,
                scope='Unweighted fixed-lag tails contract; signed proper-node/whole-word budget unproved.')
    Path('scratch-root-twolevel-lag-rectangles-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
