"""Uniform INPUT k-color rank-window bridge to actual periodic word costs.

The color block is an event in the original rank path, not a gap-prefix
distribution reset. All finite bounds are lower bounds, not optima.
"""
from math import comb,prod
from fractions import Fraction
from itertools import product
from scratch_root_periodic_first_active_branching import (
    to_inverse,cost,constants)


def capacities(N,k):
    if not 2<=k<=N:raise ValueError("require 2<=k<=N")
    return tuple((N+k-1-r)//k for r in range(k))


def state_from_counts(a):
    k=len(a);tau=sum(a)
    if k<2 or min(a)<0:raise ValueError("nonnegative k-color counts")
    return to_inverse(tuple(tau-k*v for v in a))


def count_probability(N,k,a):
    caps=capacities(N,k);tau=sum(a)
    if len(a)!=k or any(not 0<=x<=n for x,n in zip(a,caps)):
        raise ValueError("counts exceed actual physical chain lengths")
    return Fraction(prod(comb(n,x) for n,x in zip(caps,a)),comb(N,tau))


def next_color_block_probability(N,k,a):
    caps=capacities(N,k);tau=sum(a)
    if len(a)!=k or any(not 0<=x<=n for x,n in zip(a,caps)):
        raise ValueError("counts exceed actual physical chain lengths")
    if tau+k>N:return Fraction(0)
    numerator=prod(n-x for n,x in zip(caps,a))
    denominator=prod(N-tau-r for r in range(k))
    return Fraction(numerator,denominator)


def rank_window_starts(N,k):
    first=((N+2)//3+k-1)//k*k
    last=2*N//3-k
    return range(first,last+1,k)


def rank_window_count(N,k):
    first=((N+2)//3+k-1)//k*k
    last=2*N//3-k
    return max(0,(last-first)//k+1)


def finite_uniform_lower(N,k):
    if not 2<=k<=N:raise ValueError("require 2<=k<=N")
    if k>256 or (k-1)*N.bit_length()>1000000:
        return dict(status="UNKNOWN",reason="integer bit-work cap")
    C=2**(k+2)*(2*k)**((k+1)//2)
    bound=constants(k,N+k);R=bound["R"]
    answer=dict(status="LOWER_BOUND",N=N,k=k,C=C,R=R,value=Fraction(0),
                scope="uniform Fix(k) expected moves lower, not an optimum")
    if N<72*k*k:return answer
    target=N**(k-1);base=16*C*C
    if base>target:return answer
    h=0
    while base*R*R<=target:
        base*=R*R;h+=1
    windows=rank_window_count(N,k)
    assert 6*k*windows>=N
    answer.update(h=h,windows=windows,
                  value=Fraction(windows*(h+1),2*(12*k)**k))
    return answer


def exact_pattern_lower(N,k,word,max_states=200000):
    """Exact contribution of only canonical all-color rank blocks.

Returns UNKNOWN rather than a false exact lower when the state family is
too large. Other rank-block patterns are omitted nonnegative costs.
"""
    if 1 not in word or any(not isinstance(g,int) or not 0<g<N for g in word):
        raise ValueError("legal complete fixed word required")
    caps=capacities(N,k)
    if prod(n+1 for n in caps)>max_states:
        return dict(status="UNKNOWN",reason="count-state cap")
    starts=set(rank_window_starts(N,k));answer=Fraction(0);terms=0
    for a in product(*(range(n+1) for n in caps)):
        tau=sum(a)
        if tau not in starts or any(x==n for x,n in zip(a,caps)):continue
        fee,_=cost(state_from_counts(a),word)
        answer+=count_probability(N,k,a)*next_color_block_probability(N,k,a)*fee
        terms+=1
    return dict(status="EXACT_PATTERN_LOWER",value=answer,terms=terms)


def finite_window_input(N,k,a):
    caps=capacities(N,k);tau=sum(a)
    if len(a)!=k or any(not 0<=x<n for x,n in zip(a,caps)):
        raise ValueError("each color must still have one actual slot")
    assigned={}
    low=sorted(r+k*j for r in range(k) for j in range(a[r]))
    for rank,i in enumerate(low):assigned[i]=rank
    for r in range(k):assigned[r+k*a[r]]=tau+r
    high=sorted(i for i in range(N) if i not in assigned)
    for rank,i in enumerate(high,start=tau+k):assigned[i]=rank
    x=tuple(assigned[i] for i in range(N))
    assert sorted(x)==list(range(N))
    assert all(x[i]<x[i+k] for i in range(N-k))
    return x
