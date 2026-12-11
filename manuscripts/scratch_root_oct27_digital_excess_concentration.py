"""Exact ordinary-moment checks of retained irregular valuation bases."""
from fractions import Fraction
from itertools import permutations
from collections import Counter
from pathlib import Path
from random import Random
import json


def held(a,g):return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))
def power(a,k):return Fraction(a**k) if k>=0 else Fraction(1,a**(-k))


def check(a,H,counts):
    if not held(a,H):return
    h=H.bit_length()-1;n=len(a)
    gs=[next(g for g in range(1,2*max(n,H)+1) if (g&-g)==1<<v and held(a,g)) for v in range(h)]
    energy=sum(g*g-4**v for v,g in enumerate(gs))
    ds=[i-x for i,x in enumerate(a)]
    assert 4*sum(d*d for d in ds)<=n*energy
    for base in (2,3):
        rhs=Fraction(1)
        for v,g in enumerate(gs):
            rhs*=(power(base,g)+power(base,-g))/(power(base,1<<v)+power(base,-(1<<v)))
        for sign in (-1,1):
            lhs=sum((power(base,2*sign*d) for d in ds),Fraction())/n
            assert lhs<=rhs,(a,H,gs,base,sign)
            counts['exact_mgf_checks']+=1
    counts['held_basis_states']+=1
    counts['zero_energy_states']+=energy==0


def main():
    counts=Counter();rng=Random(271028)
    for n in range(2,8):
        for a in permutations(range(n)):
            for H in (2,4,8):check(a,H,counts)
    for n in (9,17,31,65):
        for H in (2,4,8,16,32,64):
            a=list(range(n));rng.shuffle(a)
            word=[H]+[rng.randrange(1,n) for _ in range(8)]+[1]
            for g in word:
                for r in range(min(g,n)):
                    a[r::g]=sorted(a[r::g])
                check(a,H,counts)
                counts['actual_prefix_checkpoints']+=1
    out={'counts':dict(counts),'scope':'Exact retained-order concentration for arbitrary one-per-valuation gap bases; acquisition fees are not claimed small.'}
    Path(__file__).with_name('scratch-root-oct27-digital-excess-concentration-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
