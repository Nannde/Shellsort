"""One computed genuine periodic comparison source, with exact rational defect.

Mutable research tool.  The defect is retained, never asserted small.
No registered verifier/audit writes.
"""
from fractions import Fraction as F
from math import gcd
from random import Random
from scratch_root_whole_word_numeric_l1_rounding import actual
from scratch_root_periodic_entropy_fee import held,matching_pass


def ceil_frac(value):return -((-value.numerator)//value.denominator)


def reference(x,q):
    n=len(x);cycles=n//gcd(n,q)
    v=[x[i]-i for i in range(n)]
    bar=[sum((F(v[(r+k*q)%n]) for k in range(cycles)),F())/cycles
         for r in range(q)]
    eta=F(1,4*cycles*q*q)
    raw=[F(r)+bar[r]+eta*r for r in range(q)]
    z=tuple(sum(ceil_frac((raw[r]-raw[s])/q) for s in range(q))
            for r in range(q))
    assert sorted(value%q for value in z)==list(range(q))
    assert sum(z)==q*(q-1)//2
    defect=sum((abs(F(v[i])-bar[i%q]) for i in range(n)),F())/n
    return z,defect


def periodic_fee(z,word):
    total=0
    for g in word:
        assert held(z,2*g) and held(z,3*g)
        z,fee=matching_pass(z,g);total+=fee
    return F(total,len(z))


def check():
    rng=Random(202610170944);histories=passes=0;nontrivial=0
    for q in range(2,18):
        c=q*(q-1)
        word=tuple(g for g in range(c-1,0,-1) if g//q<g%q)
        for _ in range(70):
            n=rng.randrange(q+1,12*q+1)
            x=list(range(n));rng.shuffle(x)
            x=actual(x,(q,q+1))[0]
            z,error=reference(x,q)
            assert held(z,q+1)
            _,moves,_=actual(x,word)
            r=periodic_fee(z,word)
            assert F(moves,n)<=r+2*error
            histories+=1;passes+=len(word)
            nontrivial+=int(moves>0)
    print(dict(ordinary_histories=histories,actual_passes=passes,
               nonzero_finite_fees=nontrivial,
               scope='computed wholeword periodic rounding; error retained'))


if __name__=='__main__':check()
