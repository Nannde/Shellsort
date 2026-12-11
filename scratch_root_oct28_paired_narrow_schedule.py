"""Strict descending coprime pairs with the production narrow-band law.

All choices and temperatures depend only on N and pre-input random bits.
This generates the law; it does not implement an offline minimizing word.
"""
K = 1 << 16
H = 1 << 272


def bands(n):
    if n < 1:
        raise ValueError('n must be positive')
    h = (n-1)//2
    while h >= H:
        yield h, h+h//K
        h = K*h//(K+1)-2


def word(n, rng):
    if n < 1:
        raise ValueError('n must be positive')
    if n == 1:
        return
    for lo, hi in bands(n):
        first = lo if lo % 2 else lo+1
        count = hi//2-lo//2
        q = first+2*rng.randrange(count)
        yield q
        yield q-2
    yield 1
