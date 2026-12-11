"""Pure algebra on the ACTUAL held-H rank ideal domain; no writes.

Certificate class obstruction, never an actual worst-input move lower.
New derivation is not Lean verified. Full random WORD, not INPUT.
"""
from fractions import Fraction as F


def pair_ideal_states(H):
    if type(H) is not int or H<1:raise ValueError('Positive integer H required')
    from itertools import product
    for states in product(range(3),repeat=H):
        low=sum((1<<i if t>=1 else 0)|(1<<(H+i) if t==2 else 0) for i,t in enumerate(states))
        yield states,low


def eligible_markers(H,low):
    for i in range(H):
        if not low>>i&1:yield i
        elif not low>>(H+i)&1:yield H+i


def held_pair_quadratic_budget(price,linear,pairs,*,max_pairs=16,max_cells=1000000):
    a=tuple(map(F,linear));N=len(a)
    if not N or N%2:raise ValueError('Two equally sized position halves required')
    H=N//2
    if any(type(v) is not int or v<0 for v in (max_pairs,max_cells)):raise ValueError('Nonnegative limits required')
    if H>max_pairs or 2*H*3**(H-1)>max_cells:return dict(status='UNKNOWN',reason='explicit ideal edge limit')
    c=F(price);b={}
    for (i,j),v in pairs.items():
        if any(type(t) is not int for t in (i,j)) or not 0<=i<j<N:raise ValueError('Valid ordered pair indices required')
        b[i,j]=F(v)
    def drift(low,z):
        return c+a[z]+sum((v for (i,j),v in b.items() if (i==z and low>>j&1)or(j==z and low>>i&1)),F(0))
    minima=[None]*N;maxima=[None]*N
    for _,low in pair_ideal_states(H):
        for z in eligible_markers(H,low):
            v=drift(low,z)
            minima[z]=v if minima[z] is None else min(minima[z],v)
            maxima[z]=v if maxima[z] is None else max(maxima[z],v)
    # Mixture: half random chain-block order; half all L then all R,
    # independently uniformly ordered within each layer.
    means=[]
    for z in range(N):
        i=z%H;is_right=z>=H;mean=c+a[z]
        for (u,v),coef in b.items():
            if z not in (u,v):continue
            other=v if u==z else u
            if other%H==i:p=F(int(is_right))
            elif is_right:p=F(3,4) if other<H else F(1,2)
            else:p=F(1,2) if other<H else F(1,4)
            mean+=coef*p
        means.append(mean)
    L=N*c+sum(a,F(0))+sum(b.values(),F(0))
    assert sum(means,F(0))==L
    nonnegative=min(minima)>=0
    if nonnegative:
        assert all(M<=4*E for M,E in zip(maxima,means))
        assert sum(maxima,F(0))<=4*L
    return dict(status='nonnegative_ideal_drifts_only' if nonnegative else 'NEGATIVE_IDEAL_DRIFT',
                totalEndpointBudget=L,minima=minima,maxima=maxima,mixtureMeans=means,
                premise='Additionally dominate ALL actual rank fees on the held-H ideal edges',
                scope='One fixed signed quadratic of initial LOW mask, constant price, all endpoint fees paid; not history/rank-dependent potentials')


def held_pair_envelope_floor(H,m):
    if any(type(v) is not int for v in (H,m)) or m<1 or H<m*m+1:raise ValueError('H>=m^2+1, m>=1 required')
    harmonic=sum((F(1,k) for k in range(1,m+1)),F(0))
    return dict(status='proved_certificate_class_floor',sumMarginalEnvelopesLower=(H-m*m)*harmonic,
                quadraticEndpointBudgetLower=F(H-m*m,4)*harmonic,
                normalizedPriceLower=F(H-m*m,8*H)*harmonic,
                scope='Held-H ideal domain ONLY; uses different actual inputs per marker, not an actual move lower')
