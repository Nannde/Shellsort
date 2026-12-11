"""Exact arithmetic of a paid-compression target, not an unpaid cost claim.

All exports are pure. No frozen modules or artifacts are imported or changed.
"""
from itertools import product
from math import gcd


def generators(Q, m, j=None):
    assert Q >= 2 and m >= 1
    if j is None:
        j = m - 1
    assert 0 <= j < m
    q = Q**m
    return (q,) + tuple(q + Q**i for i in range(j, -1, -1))


def conductor(Q, m, j=None):
    if j is None:
        j = m - 1
    q = Q**m
    return q * (Q**(m-j) - 1 + j*(Q-1))


def apery(Q, m, j=None):
    if j is None:
        j = m - 1
    q = Q**m
    result = []
    for r in range(q):
        top, rest = divmod(r, Q**j)
        length = top
        for _ in range(j):
            rest, digit = divmod(rest, Q)
            length += digit
        assert rest == 0
        result.append(q*length+r)
    return tuple(result)


def digitbox(Q, m, j=None):
    if j is None:
        j = m - 1
    q = Q**m
    radices = (Q**(m-j),) + (Q,)*j
    gs = generators(Q, m, j)[1:]
    box = tuple(sum(c*g for c,g in zip(cs,gs))
                for cs in product(*(range(e) for e in radices)))
    assert len(box) == q
    return box


def genus(Q, m, j=None):
    c = conductor(Q, m, j)
    assert c % 2 == 0
    return c//2


def binary_moment(Q, m, j=None):
    if j is None:
        j = m - 1
    q = Q**m
    gs = generators(Q,m,j)[1:]
    es = (Q**(m-j),)+(Q,)*j
    numerator = sum((e*e-1)*g*g for e,g in zip(es,gs))-(q*q-1)
    assert numerator % 24 == 0
    return numerator//24


def divisor_ray(a,b,g):
    """If coprime a,b and g|ab, {k:kg in <a,b>} is <A,B>."""
    assert a>0 and b>0 and g>0 and gcd(a,b)==1 and (a*b)%g==0
    da,db=gcd(a,g),gcd(b,g)
    assert da*db==g
    A,B=a//da,b//db
    assert gcd(A,B)==1
    return A,B


def two_member(x,a,b):
    """Membership in a coprime two-generator numerical semigroup."""
    assert x>=0 and a>0 and b>0 and gcd(a,b)==1
    if a==1 or b==1:
        return True
    r=(x*pow(b,-1,a))%a
    return r*b<=x


def initial_ray_member(Q,m,j,k):
    q=Q**m
    return two_member(k*(q+Q**j),q,q+1)


if __name__ == '__main__':
    for Q,m in ((2,3),(3,3),(4,3),(2,5),(3,5)):
        print(dict(Q=Q,m=m,q=Q**m,generators=generators(Q,m),
                   conductor=conductor(Q,m),genus=genus(Q,m),
                   binary_moment=binary_moment(Q,m)))
