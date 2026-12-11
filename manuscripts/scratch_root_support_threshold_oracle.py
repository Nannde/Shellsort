"""Unregistered NEW exact arbitrary-support threshold recursion for E_n.

Valid n>=2 max(offsets); uses399 child restriction, not generic arrays.
Explicit state limit returns UNKNOWN without cost/pass values.
"""
from fractions import Fraction as F
from functools import lru_cache


def expected_threshold_cost(n,offsets,max_states=200000):
    S=tuple(sorted(set(offsets)))
    assert S and S[0]>=1 and n>=2*S[-1]
    count=0
    class Limit(Exception):pass
    @lru_cache(None)
    def rec(s):
        nonlocal count
        count+=1
        if count>max_states:raise Limit()
        active=[a for a in S if a>s]
        if not active:return F(0),F(0)
        passes=cost=F(0)
        for a in active:
            sp=2*a-s-1
            assert sp>s
            t,w=rec(sp);passes+=1+t;cost+=n-a+w
        return passes/len(active),cost/len(active)
    try:
        t,w=rec(0)
        return dict(status='exact',meanEffectivePasses=t,meanMoves=w,states=count)
    except Limit:
        return dict(status='unknown',states=count,reason='state limit; no value')


def uniform_grid(A,p):
    assert 1<=p<=A
    return tuple((k*A+p-1)//p for k in range(1,p+1))


def lacunary_grid_support(p):
    A=4**(p-1)
    return tuple(sorted(set(4**j for j in range(p))|set(uniform_grid(A,p))))
