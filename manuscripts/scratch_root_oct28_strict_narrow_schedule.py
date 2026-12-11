"""Strictly decreasing narrow-band word law; production constants explicit.

The exact uniform-input minimizing word is mathematically defined in the
companion proof. This implements its finite-support random word law only.
"""
K=1<<16
D=1<<128
T=D*D
H=K*T
ENERGY_A=1<<100
NUMERIC_NOISE=1<<86


def odd_count(lo,hi):
    """Number of odd integers in [lo,hi), for nonnegative endpoints."""
    return hi//2-lo//2


def odd_multiple_count(lo,hi,d):
    assert d>0 and d%2
    # odd multiples d*(2j+1) less than endpoint x.
    def below(x):return (x+d-1)//(2*d)
    return below(hi)-below(lo)


def bands(n):
    assert n>=1
    h=(n-1)//2
    while h>=H:
        yield h,h+h//K
        h=K*h//(K+1)


def word(n,rng):
    """Yield a complete finite legal word, sampled before any input."""
    if n==1:return
    for lo,hi in bands(n):
        first=lo if lo%2 else lo+1
        count=odd_count(lo,hi)
        assert count>0
        yield first+2*rng.randrange(count)
    yield 1
