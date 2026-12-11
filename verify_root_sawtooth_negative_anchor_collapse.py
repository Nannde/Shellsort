"""Exact sawtooth collapse against literal insertion and closed counting.

New source-specific statement, not a candidate all-input upper.
"""
from pathlib import Path
import json
import random


def closed(v,q):
    d=len(v);P=d*q;U=[0]*d;D=[0]*d;S=0
    for a in range(d):
        for r in range(1,d):
            b=(a+r*q)%d;A=v[a]-v[b]-r*q
            J=max(0,(A+P-1)//P)
            U[a]+=J;D[b]+=J;S+=J*A-P*J*(J-1)//2
    out=[None]*d
    for a in range(d):
        t=U[a]-D[a];dest=(a+q*t)%d
        assert out[dest] is None
        out[dest]=v[a]-q*t
    assert sum(a*a for a in v)-sum(a*a for a in out)==2*q*S
    return out,sum(U),S


def literal(x,q):
    y=x[:];W=0
    for i in range(q,len(x)):
        value,j=y[i],i
        while j>=q and y[j-q]>value:
            y[j]=y[j-q];j-=q;W+=1
        y[j]=value
    return y,W


def main():
    periodic=finite=finitePrefixes=earlierChecks=0
    samples=[]
    # Every m multiple of d with m>=d is covered, including short scales.
    for d in range(2,65,2):
        for factor in sorted(set([1,2,d,2*d,5*d,100*d])):
            m=d*factor;q=m-1;A=2*m-d
            assert m>=d
            v=[A*a-A*(d-1)//2 for a in range(d)]
            expected=[(d-2)*a-(d-2)*(d-1)//2 for a in range(d)]
            out,L,S=closed(v,q)
            assert out==expected and L==d*(d-1)//2
            assert max(out)-min(out)==(d-1)*(d-2)
            assert S==(m-d+1)*d*(d*d-1)//6
            # Follow many actual lower descending -1/divisible anchors.
            after=out
            for g in sorted(set([m//(1<<k)-1 for k in range(1,8)
                                 if m//(1<<k)>1]+[m//(1<<k) for k in range(1,8)
                                 if m//(1<<k)>0]),reverse=True):
                if g>(d-1)*(d-2):
                    nextv,cost,span=closed(after,g)
                    assert nextv==after and cost==span==0
                    after=nextv
            periodic+=1
            for g in [2*m,2*m-1,4*m,4*m-1,8*m,8*m-1]:
                assert all(g+v[(a+g)%d]-v[a]>0 for a in range(d))
                earlierChecks+=1
            if d<=10 and factor==d:
                V=max(map(abs,v));n=32*(V+q+d)
                x=[i+v[i%d] for i in range(n)]
                for g in [8*m,8*m-1,4*m,4*m-1,2*m,2*m-1]:
                    y,W=literal(x,g)
                    assert y==x and W==0
                    finitePrefixes+=1
                y,W=literal(x,q)
                assert all(y[i]==i+expected[i%d] for i in range(4*V,n-4*V))
                # Inversions are direct pair counts in the original finite
                # chains, independent of the completed output.
                direct=sum(x[i]>x[j] for i in range(n) for j in range(i+q,n,q))
                assert direct==W
                finite+=1
                samples.append(dict(d=d,m=m,n=n,actualMoves=W,
                                    initialCap=V,periodicOutputCap=max(map(abs,expected))))
    result=dict(periodicCollapseChecks=periodic,literalFiniteOrbits=finite,
                literalEarlierPrefixChecks=finitePrefixes,
                retainedEarlierGapChecks=earlierChecks,samples=samples,
                scope='Exact specified source; finite boundaries separately retained; no all-input upper.')
    Path('scratch-root-sawtooth-negative-anchor-collapse-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
