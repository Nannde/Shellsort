"""Positive periodic odd-gap annealing; exact finite word generation.

High-temperature drift proof requires zero-charge power-of-two period.
Every generated gap is fixed before observing the input. Cleanup is ordinary
complete insertion Shellsort passes, not randomized region comparisons.
"""
from math import log
from fractions import Fraction
from random import Random
from scratch_root_fast_affine_pass import step
from scratch_root_periodic_first_active_branching import to_inverse


def validate_period(v):
    k=len(v)
    if k<2 or k&(k-1) or sum(v)!=0 or len({(r+x)%k for r,x in enumerate(v)})!=k:
        raise ValueError('zero-charge affine bijection of power-of-two period required')


def odd_gaps(h):
    if h<1:raise ValueError('positive integer temperature required')
    return range(h|1,2*h,2)


def positive_span_sum(v,g):
    """Independent O(k^2) sum of entry inversions weighted by numeric span."""
    from math import gcd
    k=len(v);cycle=k//gcd(k,g);P=cycle*g;total=0
    for i in range(k):
        for a in range(1,cycle+1):
            j=(i+a*g)%k
            delta=v[i]-v[j]-a*g
            count=max(0,-((-delta)//P))
            total+=count*delta-P*count*(count-1)//2
    return total


def trajectory(v,word):
    validate_period(v)
    v=list(v);W=E=0;history=[]
    for g in word:
        old=to_inverse(v);Q=sum(x*x for x in v)
        new,fee,span=step(v,g);after=to_inverse(new)
        energy=sum(abs(a-b) for a,b in zip(old,after))//g
        assert fee<=energy<=2*fee
        Qnext=sum(x*x for x in new)
        assert Q-Qnext==2*g*span
        W+=fee;E+=energy
        history.append(dict(g=g,W=fee,E=energy,Q=Q,Qnext=Qnext))
        v=new
    return tuple(v),W,E,history


def temperatures(cap,k):
    if k<2 or k&(k-1):raise ValueError('power-of-two k required')
    h=(cap-1)//2;stop=max(128,4*k);out=[]
    while h>=stop:
        out.append(h);h=(63*h+63)//64
    return tuple(out)


def pratt_below(c,cap=None):
    support=set();a=1
    limit=c if cap is None else min(c,cap)
    while a<limit:
        g=a
        while g<limit:support.add(g);g*=3
        a*=2
    return tuple(sorted(support,reverse=True))


def sampled_word(cap,k,seed=495):
    temps=temperatures(cap,k)
    if not temps:
        return dict(word=pratt_below(cap),high=(),cleanup=pratt_below(cap),
                    scope='small cap fallback, not the annealing asymptotic regime')
    rng=Random(seed);high=[]
    for h in temps:
        first=h|1;count=(2*h-1-first)//2+1
        high.append(first+2*rng.randrange(count))
    cleanup=pratt_below(256*k*k,cap)
    assert high[-1]<256*k
    word=tuple(high)+cleanup
    assert all(1<=g<cap for g in word) and word[-1]==1
    return dict(word=word,high=tuple(high),cleanup=cleanup,
                temperatures=temps,scope='word sampled before INPUT; always complete sorting')


def period_annealed_bound(cap,k):
    ts=temperatures(cap,k)
    if not ts:
        return dict(status='NOT_APPLICABLE',reason='no high phase')
    cleanup=pratt_below(256*k*k,cap)
    return dict(status='PROVED_WORD_EXPECTATION_BOUND',W=16*k*len(ts)+Fraction(k*len(cleanup),2),
                high_passes=len(ts),cleanup_passes=len(cleanup),passes=len(ts)+len(cleanup),
                premise='initial zero-charge period k with max displacement <=2*cap')
