"""All-input positive-lag stop-loss contraction and coupled exact loss.

Literal complete insertion, two shifted thresholds, ordered padded binary
fields. No registered verifier imported or modified.
"""
from pathlib import Path
import itertools
import json
import random


def pass_gap(x,q):
    y=x[:];W=0
    for i in range(q,len(y)):
        value,j=y[i],i
        while j>=q and y[j-q]>value:
            y[j]=y[j-q];j-=q;W+=1
        y[j]=value
    return y,W


def hinge(x,L,eta):
    return sum(max(x[i]-x[i+L]-eta,0) for i in range(max(0,len(x)-L)))


def mismatch_loss(x,q,L,eta,theta):
    n=len(x);P=[0]*q;M=[0]*q
    def u(i):return 0 if i<0 else 1 if i>=n else int(x[i]>theta+eta)
    def v(i):return 0 if i+L<0 else 1 if i+L>=n else int(x[i+L]>theta)
    for i in range(-L,n):
        z=u(i)-v(i)
        if z>0:P[i%q]+=1
        elif z<0:M[i%q]+=1
    return sum(min(a,b) for a,b in zip(P,M))


def check(x,q,integrate):
    y,W=pass_gap(x,q);n=len(x)
    checks=kyfan=integrals=0
    for L in range(1,n+2):
        old=sorted([max(x[i]-x[i+L],0) for i in range(max(0,n-L))],reverse=True)
        new=sorted([max(y[i]-y[i+L],0) for i in range(max(0,n-L))],reverse=True)
        s=t=0
        for a,b in zip(old,new):
            s+=a;t+=b
            assert t<=s
            kyfan+=1
        for eta in range(max(x)-min(x)+2):
            drop=hinge(x,L,eta)-hinge(y,L,eta)
            assert drop>=0
            checks+=1
            if integrate:
                # Threshold theta ranges include offset-only lower layers;
                # their directed discrepancy is zero but included exactly.
                exact=sum(mismatch_loss(x,q,L,eta,theta)
                          for theta in range(min(x)-eta,max(x)))
                assert drop==exact,(x,y,q,L,eta,drop,exact)
                integrals+=1
        # Integral rank-space unit strip recovers inversion indicators,
        # which need not be monotone though each hinge coordinate is.
        count=lambda z:sum(z[i]>z[i+L] for i in range(max(0,n-L)))
        assert count(x)==hinge(x,L,0)-hinge(x,L,1)
        assert count(y)==hinge(y,L,0)-hinge(y,L,1)
    return checks,kyfan,integrals


def main():
    passes=stoploss=kyfan=integrals=0
    for n in range(1,7):
        for tup in itertools.permutations(range(n)):
            x=list(tup)
            for q in range(1,n+2):
                a,b,c=check(x,q,n<=5)
                passes+=1;stoploss+=a;kyfan+=b;integrals+=c
    rng=random.Random(20261011336)
    for _ in range(400):
        n=rng.randrange(6,25);x=[rng.randrange(-8,17) for i in range(n)]
        q=rng.randrange(1,n+3)
        a,b,c=check(x,q,_<60)
        passes+=1;stoploss+=a;kyfan+=b;integrals+=c
    # Fixed lag inversion-count birth, not just a sum over d multiples.
    counter=None
    for n in range(3,7):
        if counter:break
        for x in itertools.permutations(range(n)):
            if counter:break
            for q in range(2,n):
                y,W=pass_gap(list(x),q)
                for L in range(1,n):
                    before=sum(x[i]>x[i+L] for i in range(n-L))
                    after=sum(y[i]>y[i+L] for i in range(n-L))
                    if after>before:
                        counter=dict(x=x,y=y,q=q,L=L,W=W,before=before,after=after,
                                     oldH0=hinge(x,L,0),oldH1=hinge(x,L,1),
                                     newH0=hinge(y,L,0),newH1=hinge(y,L,1))
                        break
    assert counter
    result=dict(literalCompletePasses=passes,stopLossCoordinates=stoploss,
                largestKPositiveDifferenceChecks=kyfan,
                exactCoupledThresholdIntegrals=integrals,
                fixedLagCountBirth=counter,
                scope='All-input stop-loss contraction, not rank-unweighted cost payment.')
    Path('scratch-root-shifted-lag-stoploss-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
