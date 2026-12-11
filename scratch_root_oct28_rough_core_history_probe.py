"""Paid finite histories for the unresolved {1,5,11} priority family.

This is a diagnostic, not an asymptotic lower-bound verifier. Its finite
source is constructed directly rather than importing a mutable audit.
"""
from fractions import Fraction
from pathlib import Path
import json


def source_displacements(m,k):
    R=1<<m
    v=[]
    for i in range(R):
        z=i
        for b in range(k-1,-1,-1):
            q=3**b
            z+=q*((R-1)-2*((pow(3*q,-1,R)*z)%R))
        v.append(z-i)
    assert sum(v)==0 and len({(i+v[i])%R for i in range(R)})==R
    return v


def requests(n,cores):
    result=[]
    power2=1
    while power2<n:
        smooth=power2
        while smooth<n:
            for r in cores:
                if r*smooth<n:
                    result.append((smooth*smooth*r,r*smooth,r))
            smooth*=3
        power2*=2
    result.sort(reverse=True)
    return [(g,r) for _,g,r in result]


def periodic(v,cores):
    v=v.copy()
    R=len(v)
    cutoff=2*max(map(abs,v))+2
    total=0
    fees={str(r):0 for r in cores}
    active=0
    for g,r in requests(cutoff,cores):
        # Already acquired parent orders imply actual swaps form a matching.
        assert all(2*g+v[(i+2*g)%R]>v[i] and
                   3*g+v[(i+3*g)%R]>v[i] for i in range(R))
        inv=[i for i in range(R) if v[i]>g+v[(i+g)%R]]
        chosen=set(inv)
        assert all((i+g)%R not in chosen for i in inv)
        out=v.copy()
        for i in inv:
            j=(i+g)%R
            out[i]=v[j]+g
            out[j]=v[i]-g
        v=out
        fees[str(r)]+=len(inv)
        total+=len(inv)
        active+=bool(inv)
    assert v==[0]*R
    return dict(period=R, moves_per_period=total, fees_by_core=fees,
                active_passes=active, finite_cutoff=cutoff)


def insertion(a,g):
    W=C=B=0
    for i in range(g,len(a)):
        B+=1
        key,j=a[i],i
        while j>=g:
            C+=1
            if a[j-g]<=key:
                break
            a[j]=a[j-g]
            j-=g
            W+=1
        a[j]=key
    return W,C,B


def finite(m,k,extra,cores):
    v=source_displacements(m,k)
    R=len(v)
    n=10*R*3**k+extra
    raw=[i+v[i%R] for i in range(n)]
    ordered=sorted(raw)
    ranks={key:r for r,key in enumerate(ordered)}
    assert len(ranks)==n
    x=[ranks[key] for key in raw]
    a=x.copy()
    total=[0,0,0]
    fees={str(r):0 for r in cores}
    active=0
    for g,r in requests(n,cores):
        assert all(a[i]<a[i+2*g] for i in range(n-2*g))
        assert all(a[i]<a[i+3*g] for i in range(n-3*g))
        inv=[i for i in range(n-g) if a[i]>a[i+g]]
        marked=set(inv)
        assert all(i+g not in marked for i in inv)
        expected=a.copy()
        for i in inv:
            expected[i],expected[i+g]=a[i+g],a[i]
        cost=insertion(a,g)
        assert a==expected and cost[0]==len(inv)
        assert cost[0]<=cost[1]<=cost[0]+cost[2]
        total=[a+b for a,b in zip(total,cost)]
        fees[str(r)]+=cost[0]
        active+=bool(inv)
    assert a==list(range(n))
    return dict(m=m,k=k,n=n,cores=list(cores),passes=len(requests(n,cores)),
                active_passes=active,moves=total[0],comparisons=total[1],
                scans=total[2],fees_by_core=fees,
                normalized_moves=str(Fraction(total[0],n*m*k)))


def main():
    period_rows=[]
    for m,k in [(3,3),(4,4),(5,5),(6,6),(8,8),(10,10),(12,12),
                (8,3),(8,6),(8,12),(4,10)]:
        v=source_displacements(m,k)
        original=periodic(v,[1])
        assert 2*original['moves_per_period']==len(v)*m*k
        altered=periodic(v,[1,5,11])
        period_rows.append(dict(m=m,k=k,pratt=original,mixed=altered,
            mixed_to_pratt=str(Fraction(altered['moves_per_period'],original['moves_per_period']))))
    ordinary=[]
    for m,k in [(2,3),(3,3),(3,4),(4,4),(5,5)]:
        for extra in [0,1]:
            for cores in [[1],[1,5,11]]:
                ordinary.append(finite(m,k,extra,cores))
    result=dict(status='PASS',periodic_cases=period_rows,ordinary_cases=ordinary,
                scope='finite diagnostic only; no asymptotic extrapolation or minimax claim')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',periodic_pairs=len(period_rows),ordinary_histories=len(ordinary),
                         largest_n=max(row['n'] for row in ordinary),
                         periodic_ratios=[dict(m=row['m'],k=row['k'],ratio=row['mixed_to_pratt']) for row in period_rows],
                         last_ordinary=ordinary[-2:])))


if __name__=='__main__':
    main()
