"""Fresh finite certificate for the explicit three-rail signed bank.

Exact integer/rational coefficients; no frozen verifier or audit files.
"""
from fractions import Fraction
from itertools import product
from random import Random
from collections import defaultdict
import json


def sm(limit):
    ss=set()
    a=1
    while a<=limit:
        b=a
        while b<=limit:
            ss.add(b)
            b*=3
        a*=2
    return ss


def coefficients(n,p):
    ss=sm(n)
    bp=sum((2**a*3**b)**(p+1) for a in range(4) for b in range(3))
    cp=min(Fraction(1,4*(16**p+27**p)),Fraction(1,164*bp))
    ks=[Fraction(0)]*n
    for h in range(1,n):
        if h in ss:
            ks[h]=cp*h**p
        else:
            for r in (5,11,17):
                if h%r==0 and h//r in ss:
                    ks[h]=-Fraction((h//r)**p)
    return ss,cp,bp,ks


def probe_check(x):
    desc=[i for i in range(len(x)-1) if x[i:i+2]==(1,0)]
    d5=sum(x[i]>x[i+5] for i in range(len(x)-5))
    d11=sum(x[i]>x[i+11] for i in range(len(x)-11))
    assert len(desc)<=41*(d5+d11+1)
    return len(desc)


if __name__=='__main__':
    arithmetic=0
    for p in (0,1,2,3):
        ss,cp,bp,_=coefficients(100,p)
        loads=defaultdict(Fraction)
        for g in sorted(sm(10**9)):
            if g%16==0:
                u,v=5*(g//16),11*(g//16)
            elif g%27==0:
                u,v=10*(g//27),17*(g//27)
            else:
                assert g<=72
                continue
            assert u+v==g
            for r,h in ((5,u),(11,v)) if g%16==0 else ((5,u),(17,v)):
                assert h%r==0 and h//r in sm(10**9)
                loads[(r,h//r)]+=cp*g**p
            arithmetic+=1
        for (r,s),load in loads.items():
            assert load<=Fraction(s**p,4)
    binary=probes=0
    for n in range(1,14):
        _,cp,bp,ks=coefficients(n,1)
        for x in product((0,1),repeat=n):
            val=sum((ks[j-i] for i in range(n) for j in range(i+1,n)
                     if x[i]>x[j]),Fraction(0))
            assert val<=41*cp*bp<=Fraction(1,4)
            probes+=probe_check(x)
            binary+=1
    rng=Random(1910202634)
    for n in (100,300,1000):
        for _ in range(100):
            x=tuple(rng.randrange(2) for _ in range(n))
            probes+=probe_check(x)
            binary+=1
    print(json.dumps(dict(positive_arithmetic_splits=arithmetic,
                          binary_strings=binary,descents=probes,
                          exact_rail_load_and_probe_lemma='PASS')))
