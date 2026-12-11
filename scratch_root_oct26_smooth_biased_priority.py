"""All-N parent-ready full-support priorities; exploratory, no bound claimed.

g=s*r, s=2^a 3^b and gcd(r,6)=1. Sort by s^v r^u decreasing,
then by g decreasing, with integers 0<=u<=v. No floating comparisons.
Only exact semigroup-held passes may optionally be deleted.
"""
from __future__ import annotations
import argparse
import json
from fractions import Fraction
from math import gcd,isqrt


def split(g):
    r=g
    for p in (2,3):
        while r%p==0:
            r//=p
    return g//r,r


def word(n,u=1,v=2,reduce=True):
    assert n>=1 and 0<=u<=v and v>=1
    raw=sorted(range(1,n),key=lambda g:(split(g)[0]**v*split(g)[1]**u,g),reverse=True)
    seen=set()
    for g in raw:
        assert all(p*g>=n or p*g in seen for p in (2,3))
        seen.add(g)
    if not reduce:
        return tuple(raw)
    bits=1;mask=(1<<n)-1;out=[]
    for g in raw:
        if bits>>g&1:
            continue
        assert all(p*g>=n or bits>>(p*g)&1 for p in (2,3))
        out.append(g)
        # 2g already held, so one shift is the exact positive closure.
        bits=(bits|(bits<<g))&mask
    assert n<=1 or out[-1]==1
    return tuple(out)


def logarithmic_word(n,u=1,v=1,reduce=True):
    """Priority g / bitlength(rough(g))^(u/v), exact rational comparison.

    A logarithmic delay keeps growing rough cores in play where a fixed
    power delay eventually has only finitely many nonheld core types.
    That possibility is not a claim that infinitely many actually survive.
    """
    assert n>=1 and u>=0 and v>=1
    raw=sorted(range(1,n),key=lambda g:(
        Fraction(g**v,split(g)[1].bit_length()**u),g),reverse=True)
    if not reduce:
        return tuple(raw)
    bits=1;mask=(1<<n)-1;out=[]
    for g in raw:
        if bits>>g&1:continue
        assert all(p*g>=n or bits>>(p*g)&1 for p in (2,3))
        out.append(g);bits=(bits|(bits<<g))&mask
    assert n<=1 or out[-1]==1
    return tuple(out)


def valuation_word(n,base=3,reduce=True):
    """Replace the power-of-two factor by base**valuation in priority only.

    Physical gaps are unchanged. base=3 aligns the smooth total-degree
    layers while allowing every odd rough core to interleave between them.
    """
    assert n>=1 and base>=2
    def priority(g):
        s=g&-g;a=s.bit_length()-1
        return base**a*(g//s),g
    raw=sorted(range(1,n),key=priority,reverse=True)
    if not reduce:return tuple(raw)
    bits=1;mask=(1<<n)-1;out=[]
    for g in raw:
        if bits>>g&1:continue
        assert all(p*g>=n or bits>>(p*g)&1 for p in (2,3))
        out.append(g);bits=(bits|(bits<<g))&mask
    assert n<=1 or out[-1]==1
    return tuple(out)


def prime_degree_word(n,tie='ascending',reduce=True):
    """Order by TOTAL prime-factor count, then a fixed numerical tie rule.

    Every prime factor contributes, unlike a finite rough-core dictionary.
    Both mandatory parents have one more prime factor. No input is read.
    """
    assert n>=1 and tie in ('ascending','descending')
    omega=[0]*n
    spf=list(range(n))
    for p in range(2,n):
        if spf[p]==p:
            for k in range(p*p,n,p):
                if spf[k]==k:spf[k]=p
        omega[p]=1+omega[p//spf[p]]
    raw=sorted(range(1,n),key=lambda g:(-omega[g],g if tie=='ascending' else -g))
    if not reduce:return tuple(raw)
    bits=1;mask=(1<<n)-1;out=[]
    for g in raw:
        if bits>>g&1:continue
        assert all(p*g>=n or bits>>(p*g)&1 for p in (2,3))
        out.append(g);bits=(bits|(bits<<g))&mask
    assert n<=1 or out[-1]==1
    return tuple(out)


def compile_requests(n,requests):
    """Exact matching refinement, skipping only current held gaps."""
    bits=1;mask=(1<<n)-1;out=[]
    def acquire(g):
        nonlocal bits
        if g>=n or bits>>g&1:return
        acquire(2*g);acquire(3*g)
        if bits>>g&1:return
        out.append(g);bits=(bits|(bits<<g))&mask
    for g in requests:
        assert 0<g<n
        acquire(g)
    if n>1:acquire(1)
    return tuple(out)


def rotation_word(n):
    """An all-N modular-rotation request order, followed by paid parents.

    The golden-step choice is exact; adjusting to a coprime step is part of
    the definition, not a claim of a uniform discrepancy estimate.
    """
    if n<=1:return ()
    a=max(1,(isqrt(5*n*n)-n)//2)
    while gcd(a,n)!=1:a-=1
    requests=[k*a%n for k in range(1,n) if k*a%n!=1]+[1]
    return compile_requests(n,requests)


def fibonacci_requests(n):
    if n<=1:return ()
    a,m=1,2
    while m<n:a,m=m,a+m
    return tuple(g for k in range(1,m) if 1<(g:=k*a%m)<n)+(1,)


def fibonacci_word(n):
    return compile_requests(n,fibonacci_requests(n)) if n>1 else ()


def digital_word(n,gray=False):
    if n<=1:return ()
    b=(n-1).bit_length()
    def rev(i):
        r=0
        for _ in range(b):r=2*r+(i&1);i>>=1
        return r
    requests=[rev(i^(i>>1) if gray else i) for i in range(1,1<<b)]
    requests=[g for g in requests if 1<g<n]+[1]
    return compile_requests(n,requests)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--sizes',nargs='+',type=int,default=[12,14,16,18])
    p.add_argument('--denominator',type=int,default=8)
    a=p.parse_args()
    from scratch_root_oct24_boolean_word_search import Oracle
    for n in a.sizes:
        o=Oracle(n)
        memo={}
        for u in range(a.denominator+1):
            f=Fraction(u,a.denominator)
            w=word(n,f.numerator,f.denominator)
            if w not in memo:
                value,x,cost=o.evaluate(w,'moves',True)
                memo[w]=(value,x,cost)
            value,x,cost=memo[w]
            print(json.dumps(dict(n=n,gamma=str(f),word=w,exact_worst_moves=value,
                                  witness=x,witness_cost=cost)),flush=True)
