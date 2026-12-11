"""Independent exact arithmetic/finite-source audit of the triangle reprice.

No candidate/kernel/discovery/old-verifier import. Actual balanced all-K
scope comes from the analytic pigeonhole proof, not the smaller replicas.
"""
from pathlib import Path
from math import gcd
import random
import json


def inv(x):
    if len(x)<2:return list(x),0
    mid=len(x)//2;l,L=inv(x[:mid]);r,R=inv(x[mid:]);a=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:a.append(l[i]);i+=1
        else:a.append(r[j]);j+=1;total+=len(l)-i
    return a+l[i:]+r[j:],total


def tail(x):
    even,R=inv(x[::2]);odd,S=inv(x[1::2]);y=[v for pair in zip(even,odd) for v in pair]
    _,I=inv(y)
    return R+S+I


def box_character(d,Q,head):
    seen={}
    for j in range(Q**len(head)+1):
        box=tuple((Q*((j*g)%d))//d for g in head)
        if box in seen:
            t=j-seen[box]
            assert 1<=t<=Q**len(head)
            assert all(Q*min((t*g)%d,d-(t*g)%d)<d for g in head)
            return t
        seen[box]=j
    raise AssertionError('finite pigeonhole failure')


def main():
    parameterCases=0
    for K in range(12,4097):
        B=1<<K;H=K*B;b=H//2;l=K//4
        assert H%2==0 and H//K==B and H%(2*K)==0
        assert (K+1)*(1<<(K+1))>H
        assert K+(B+1)*l<=b-1
        assert K+l-4>=5 and K+l-4<b and B+2*K<=2*B
        # N=m²>=4d and A<m follow without forming astronomical N.
        assert b>=3 and l<=K
        parameterCases+=1
    rng=random.Random(36820261014);replicas=[]
    phaseChecks=oldGapChecks=oldCoords=pairChecks=finitePositions=0
    # Dense checks of the exact floor/ceil Lipschitz rule, arbitrary gcds.
    for d in [17,31,63,127,255]:
        for t in [1,2,3,5]:
            for A in [4,16,32,64]:
                F=[A*min(t*r%d,d-t*r%d)//d for r in range(d)]
                for g in range(d):
                    phase=min(t*g%d,d-t*g%d)
                    ceiling=(A*phase+d-1)//d
                    assert max(F[r]-F[(r+g)%d] for r in range(d))<=ceiling
                    phaseChecks+=d
    for B,m in [(64,512),(128,1024),(256,2048)]:
        d=m-1;N=B*m;Q=2;A=B*Q//16;head=[rng.randrange(N//2,N)]
        # These are spacing/phase replicas with one head constraint, NOT
        # the actual R=B parameter law at their small finite lengths.
        assert B*Q**(len(head)+1)<d
        t=box_character(d,Q,head);assert B*Q*t<=d
        D=d//gcd(t,d);assert D>=B*Q
        F=[A*min(t*r%d,d-t*r%d)//d for r in range(d)]
        S=sum(F);v=[d*f-S for f in F]
        prefix=set(head)
        c=1
        while c<=B:
            for g in [c*m,c*m-1]:
                if d<=g<N:prefix.add(g)
            c*=2
        for g in prefix:
            assert all(g+v[(r+g)%d]-v[r]>0 for r in range(d))
            oldGapChecks+=1;oldCoords+=d
        x=[i+v[i%d] for i in range(N)]
        assert len(set(x))==N
        for g in prefix:
            assert all(x[i]<x[i+g] for i in range(N-g))
        _,I=inv(x);T=tail(x)
        assert I<=3*T and T<=I
        low=[r for r in range(d) if 8*(t*r%d)<=d or 8*(t*r%d)>=7*d]
        high=[r for r in range(d) if 8*(t*r%d)>=3*d and 8*(t*r%d)<=5*d]
        assert len(low)*8>=d and len(high)*8>=d
        assert all(8*F[r]<=A for r in low)
        assert all(8*(F[r]+1)>=3*A for r in high)
        if A>=32:
            roots=sum((N//2-1-r)//d+1 for r in high if r<N//2)
            hmax=A//16;subset=roots*len(low)*hmax
            assert roots*32>=N and hmax*32>=A and I>=subset
            assert I*8192>=N*d*A
            for _ in range(1024):
                r=rng.choice(high);s=rng.choice(low);h=rng.randrange(1,hmax+1)
                maxrow=(N//2-1-r)//d;i=rng.randrange(maxrow+1)*d+r
                j=i+h*d+s-r
                assert i<j<N and x[i]>x[j];pairChecks+=1
        # All prefix passes genuinely have W=0, C=N-g; q-tail is computed
        # independently as chain inversions, not a periodic finite equality.
        block=[g for g in prefix if g<N-1];P=len(block)
        assert P<=2*B
        if A>=32:
            from fractions import Fraction
            ratio=Fraction(T,m)*(1-Fraction(1,B))/(N*P)
            assert ratio>=Fraction(Q,3145728)
        replicas.append(dict(B=B,m=m,d=d,N=N,headConstraints=len(head),character=t,
                             A=A,phaseOrbit=D,prefixPasses=len(prefix),ordinaryInversions=I,
                             actualTailMoves=T,allPrefixMoves=0,
                             allPrefixComparisons=sum(N-g for g in prefix)))
        finitePositions+=N
    audit=dict(scope='Actual balanced all-K arithmetic plus independently labeled smaller one-head finite replicas; analytic universal pigeonhole supplies actual R=B existence.',
               leanVerified=False,actualParameterCases=parameterCases,
               floorTriangleResidueChecks=phaseChecks,replicas=len(replicas),
               finitePrefixGapChecks=oldGapChecks,finitePrefixResidueChecks=oldCoords,
               finiteInputPositions=finitePositions,explicitInversionPairs=pairChecks,rows=replicas)
    Path('scratch-root-negative-cut-triangular-reprice-obstruction-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
