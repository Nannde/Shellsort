"""Exact finite ordinary-input tests for mixed divisor-chain concentration."""
from fractions import Fraction
from itertools import permutations
from math import gcd,prod
from random import Random
from collections import Counter
from pathlib import Path
import json


def held(a,g):return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))
def pw(a,k):return Fraction(a**k) if k>=0 else Fraction(1,a**(-k))
def digit(base,b,g):return sum((pw(base,g*(2*j-b+1)) for j in range(b)),Fraction())/b


def check(a,bs,c):
    H=prod(bs);n=len(a)
    if not held(a,H):return
    d=1;ratio={base:Fraction(1) for base in (2,3)};energy=0
    for b in bs:
        g=next(g for g in range(d,n+2*H+1,d) if gcd(g//d,b)==1 and held(a,g))
        energy+=(b*b-1)*(g*g-d*d)
        for base in ratio:ratio[base]*=digit(base,b,g)/digit(base,b,d)
        d*=b
    ds=[i-x for i,x in enumerate(a)]
    assert 12*sum(x*x for x in ds)<=n*energy
    for base in ratio:
        for sign in (-1,1):
            lhs=sum((pw(base,2*sign*x) for x in ds),Fraction())/n
            assert lhs<=ratio[base],(a,bs,base,sign)
            c['exact_moment_checks']+=1
    c['basis_states']+=1;c['zero_energy_states']+=energy==0


def main():
    families=((3,),(4,),(2,3),(3,2),(2,2,3),(3,2,2),(4,3),(3,4),(2,5),(5,2))
    c=Counter();rng=Random(271029)
    for n in range(2,7):
        for a in permutations(range(n)):
            for bs in families:check(a,bs,c)
    for n in (9,17,31,65):
        for bs in families:
            a=list(range(n));rng.shuffle(a)
            for g in [prod(bs)]+[rng.randrange(1,n) for _ in range(5)]+[1]:
                for r in range(min(g,n)):a[r::g]=sorted(a[r::g])
                check(a,bs,c);c['actual_prefix_checkpoints']+=1
    out={'counts':dict(c),'scope':'Mixed-radix held orders, exact ordinary moment ratios and excess variance; no acquisition or full-rate claim.'}
    Path(__file__).with_name('scratch-root-oct27-mixed-radix-excess-concentration-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
