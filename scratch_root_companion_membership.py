"""Exact infinite C_k membership from the proved late ternary gluings.

No finite tail is silently added. Call held(k,value,n) when actual array
vacuity is intended. The algorithm is arithmetic, not a sorting upper.
"""
from functools import lru_cache
from heapq import heappop,heappush


@lru_cache(None)
def apery(k):
    if not 3<=k<=8:raise ValueError('base Apéry table requires 3<=k<=8')
    generators=[4**j*3**(k-j)-3**k for j in range(2,k+1)]
    m=generators[0];dist=[None]*m;dist[0]=0;heap=[(0,0)]
    while heap:
        value,residue=heappop(heap)
        if value!=dist[residue]:continue
        for g in generators:
            v=value+g;r=v%m
            if dist[r] is None or v<dist[r]:
                dist[r]=v;heappush(heap,(v,r))
    assert all(v is not None for v in dist)
    return tuple(dist)


def contains(k,value):
    if not isinstance(k,int) or k<2:raise ValueError('k must be integer >=2')
    if not isinstance(value,int):raise ValueError('value must be an integer')
    if value<0:return False
    if k==2:return value%7==0
    if k>=9:
        pow4=4**k;pow3=3**k
        while k>=9:
            r=pow4-pow3
            # r=1 mod3; canonical coefficient is the least residue of value.
            value=(value-(value%3)*r)//3
            if value<0:return False
            k-=1;pow4//=4;pow3//=3
    table=apery(k);return value>=table[value%len(table)]


def held(k,value,n):
    if n<1:raise ValueError('actual array length must be positive')
    return value>=n or contains(k,value)


def conductor(k):
    if k==2:raise ValueError('C2=<7> has no finite conductor')
    if k<3:raise ValueError('k must be integer >=3')
    base=min(k,8);table=apery(base);F=max(table)-len(table)
    pow4=4**base;pow3=3**base
    for _ in range(base+1,k+1):
        pow4*=4;pow3*=3;F=3*F+2*(pow4-pow3)
    return F+1
