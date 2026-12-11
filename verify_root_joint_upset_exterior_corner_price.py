"""Independent arbitrary joint-upset growth and actual complete-pass families.

No constructor/kernel/discovery/frozen verifier import. Exact analytic family
and actual third-key corner counts are checked separately.
"""
from itertools import permutations,combinations
from pathlib import Path
import random
import json


def inv(x):return [(x[j],x[i],i,j) for i in range(len(x)) for j in range(i+1,len(x)) if x[i]>x[j]]


def stock(x,J):return sum(J(*r) for r in inv(x))


def union_upset(targets):
    return lambda b,a,i,j:int(any(b<=bb<aa<=a and i<=ii<jj<=j for bb,aa,ii,jj in targets))


def literal(x,q,J,stats):
    x=x[:];W=C=E=0
    for i in range(q,len(x)):
        j=i
        while j>=q:
            C+=1
            if x[j-q]<x[j]:break
            left=j-q;A=x[left];B=x[j]
            corners=sum(z>A for z in x[:left])+sum(z<B for z in x[j+1:])
            before=stock(x,J);w=J(B,A,left,j)
            x[left],x[j]=x[j],x[left]
            assert stock(x,J)-before<=corners-w
            E+=corners;W+=1;j-=q;stats['literalExchangeGrowthChecks']+=1
    return x,W,C,E


def main():
    rng=random.Random(35820261014)
    stats=dict(arbitraryJointUpsetExchangeChecks=0,exactExteriorPositionChecks=0,
               literalExchangeGrowthChecks=0,wholePrefixOccupationChecks=0,
               oldSemigroupCornerHoleChecks=0,temporaryViolationCorrections=0,
               firstExchangeHoleChecks=0,checkpointScopeCounterexamples=0,
               sharpFamilyPasses=0,
               exactSharpFamilyStockChecks=0,extensiveHallDeficitChecks=0,
               quadraticComparisonPriceFailures=0,fullDescendingZeroCornerChecks=0)
    for n in range(2,7):
        ints=list(combinations(range(n),2))
        for x in permutations(range(n)):
            for i,j in ints:
                A=x[i];B=x[j]
                if A<B:continue
                targets=[(bb,aa,ii,jj) for (bb,aa),(ii,jj) in zip(rng.sample(ints,min(3,len(ints))),rng.sample(ints,min(3,len(ints))))]
                J=union_upset(targets)
                E=sum(z>A for z in x[:i])+sum(z<B for z in x[j+1:])
                y=list(x);y[i],y[j]=y[j],y[i]
                assert stock(y,J)-stock(x,J)<=E-J(B,A,i,j)
                assert E<=n-(j-i)-1
                stats['arbitraryJointUpsetExchangeChecks']+=1
                stats['exactExteriorPositionChecks']+=1
    for trial in range(80):
        n=rng.randrange(4,17);x=rng.sample(range(n),n);initial=x[:]
        ints=list(combinations(range(n),2))
        targets=[(*rng.choice(ints),*rng.choice(ints)) for _ in range(6)]
        J=union_upset(targets);Phi0=stock(x,J);totalE=0
        old=[]
        for q in [rng.randrange(1,n+3) for _ in range(10)]+[1]:
            # Compute actual full old-semigroup below N once per pass.
            S=[False]*n;S[0]=True
            for L in range(1,n):S[L]=any(g<=L and S[L-g] for g in old)
            assert all(not S[j-i] for b,a,i,j in inv(x))
            passW=0
            for i in range(q,n):
                j=i
                while j>=q and x[j-q]>x[j]:
                    l=j-q;A=x[l];B=x[j]
                    left=[h for h in range(l) if x[h]>A]
                    right=[h for h in range(j+1,n) if x[h]<B]
                    holes=sum(not S[L] for L in range(q+1,j+1))+sum(not S[L] for L in range(q+1,n-l))
                    Z=sum(S[jj-ii] for bb,aa,ii,jj in inv(x))
                    assert len(left)+len(right)<=holes+Z
                    if Z:stats['temporaryViolationCorrections']+=1
                    if passW==0:
                        assert Z==0 and len(left)+len(right)<=holes
                        stats['firstExchangeHoleChecks']+=1
                    E=len(left)+len(right);before=stock(x,J)
                    x[l],x[j]=x[j],x[l]
                    assert stock(x,J)-before<=E-J(B,A,l,j)
                    totalE+=E;j-=q
                    passW+=1
                    stats['oldSemigroupCornerHoleChecks']+=1
            old.append(q)
            assert all(x[i]<x[i+g] for g in old for i in range(n-g))
            assert stock(x,J)-Phi0<=totalE
            stats['wholePrefixOccupationChecks']+=1
        assert x==sorted(initial)
    # The real microswap scope counterexample; whole old order is restored
    # after the complete pass, but its temporary lag3 violation is present.
    initial=[3,0,2,4,1];assert all(initial[i]<initial[i+3] for i in range(2))
    intermediate=initial[:];intermediate[0],intermediate[1]=intermediate[1],intermediate[0]
    assert intermediate==[0,3,2,4,1] and intermediate[1]>intermediate[4]
    assert intermediate[1]>intermediate[2] and intermediate[4]<intermediate[2]
    final,W,C,E=literal(initial,1,lambda b,a,i,j:0,stats)
    assert final==sorted(initial)
    stats['checkpointScopeCounterexamples']+=1
    rows=[]
    for k,m in [(k,m) for k in range(1,13) for m in range(1,13)]+[(32,32),(64,64),(128,128)]:
        g=k+m;n=2*g
        x=[2*m+2*r+1 for r in range(k)]+list(range(m))+[2*m+2*r for r in range(k)]+list(range(m,2*m))
        assert sorted(x)==list(range(n))
        # Independent compact existential threshold evaluation of the union.
        def J(b,a,i,j):
            lo=max(0,b-m);hi=min(m-1,j-g-k)
            if lo>hi:return 0
            small=max(0,i)<=min(k-1,(a-2*m)//2)
            large=max(0,i-g)<=min(k-1,(a-2*m-1)//2)
            return int(small or large)
        targets=[(m+t,2*m+2*r,r,g+k+t) for r in range(k) for t in range(m)]
        targets+=[(m+t,2*m+2*r+1,g+r,g+k+t) for r in range(k) for t in range(m)]
        if n<=20:
            direct=union_upset(targets)
            for rect in inv(x):assert direct(*rect)==J(*rect)
        before=stock(x,J);y,W,C,E=literal(x,g,J,stats)
        assert W==k and C==g and E==k*m
        assert before==k*m and stock(y,J)==2*k*m
        assert y==[2*m+2*r for r in range(k)]+list(range(m))+[2*m+2*r+1 for r in range(k)]+list(range(m,2*m))
        stats['sharpFamilyPasses']+=1;stats['exactSharpFamilyStockChecks']+=1
        # Independent individual parent sets for small instances; larger
        # counts use the analytic exact uniqueness equations r/t above.
        if n<=24:
            parents=inv(x);neighbors=set()
            for target_index,(b,a,i,j) in enumerate(targets):
                options=[idx for idx,(bb,aa,ii,jj) in enumerate(parents) if bb<=b<a<=aa and ii<=i<j<=jj]
                if target_index<k*m:assert len(options)==1
                else:
                    r=(target_index-k*m)//m
                    assert len(options)==k-r
                neighbors.update(options)
            assert len(neighbors)==k*m<len(targets)
            stats['extensiveHallDeficitChecks']+=1
        if k==1:assert E==n-g-1
        if k==m:
            assert stock(y,J)-before==n*n//16 and W==n//4 and C==n//2
            stats['quadraticComparisonPriceFailures']+=1
        rows.append(dict(k=k,m=m,N=n,gap=g,moves=W,comparisons=C,
                         actualExteriorCorners=E,jointStockBefore=before,jointStockAfter=stock(y,J)))
    # Maximum-span full descending calibration: zero exterior corners at
    # EVERY real exchange; does not assert that total moves are small.
    for n in range(2,41):
        x=list(range(n//2,n))+list(range(n//2))
        for q in range(n-1,0,-1):
            for i in range(q,n):
                j=i
                while j>=q and x[j-q]>x[j]:
                    l=j-q;A=x[l];B=x[j]
                    assert all(z<A for z in x[:l]) and all(z>B for z in x[j+1:])
                    x[l],x[j]=x[j],x[l];j-=q
                    stats['fullDescendingZeroCornerChecks']+=1
        assert x==list(range(n))
    audit=dict(scope='Actual arbitrary joint-upset exterior growth bound and one complete linear-cost/quadratic-stock-birth family; not Shellsort complexity lower or candidate rejection.',
               **stats,sharpFamilyRows=rows)
    Path('scratch-root-joint-upset-exterior-corner-price-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='sharpFamilyRows'}),flush=True)


if __name__=='__main__':main()
