"""Input-independent conditional narrow sampling with a large-gcd filter."""
from math import gcd

K = 1 << 16
H = 1 << 480


def sample_anchor(h, previous, rng):
    first = h if h % 2 else h+1
    count = (h+h//K)//2-h//2
    if h < H or count <= 0:
        raise ValueError('sampling requires a production high-temperature band')
    while True:
        q = first+2*rng.randrange(count)
        if previous is None or gcd(previous, q)**3 <= h:
            return q


def word(n, rng):
    if n < 1:
        raise ValueError('n must be positive')
    if n == 1:
        return
    h = (n-1)//2
    previous = None
    while h >= H:
        q = sample_anchor(h, previous, rng)
        yield q
        yield q-2
        previous = q
        h = K*h//(K+1)-2
    yield 1
