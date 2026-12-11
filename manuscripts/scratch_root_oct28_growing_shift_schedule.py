"""Size-dependent translated-gcd filtering, then paid ordinary paired cooling."""
from math import gcd, isqrt

K = 1 << 16
BASE_H = 1 << 272


def parameters(shifts):
    shifts = tuple(sorted(set(shifts)))
    if any(not isinstance(s, int) for s in shifts):
        raise ValueError('shifts must be integers')
    M = max(map(abs, shifts), default=0)
    ell = (len(shifts)+M+3).bit_length()
    r = 2*M+5
    return shifts, 1 << (480+48*ell), r


def draw(h, previous, shifts, filter_h, rng):
    if h < BASE_H:
        raise ValueError('draw requires a high-phase entry')
    first = h if h % 2 else h+1
    count = (h+h//K)//2-h//2
    while True:
        q = first+2*rng.randrange(count)
        if (previous is None or h < filter_h or
                all(gcd(previous+s,q+s)**3 <= h for s in shifts)):
            return q


def word(n, shifts, rng):
    if n < 1:
        raise ValueError('n must be positive')
    shifts, filter_h, _ = parameters(shifts)
    if n == 1:
        return
    h = (n-1)//2
    previous = None
    while h >= BASE_H:
        q = draw(h, previous, shifts, filter_h, rng)
        yield q
        yield q-2
        previous = q
        h = K*h//(K+1)-2
    yield 1


def quantitative_gate(n, shifts):
    """Return exact eligibility of the proved source; not a worst-case solver."""
    shifts, filter_h, r = parameters(shifts)
    root = isqrt(n//(1024*K*r))
    D = 0 if root == 0 else 1 << (root.bit_length()-1)
    return dict(eligible=D >= filter_h, D=D, filter_h=filter_h, r=r,
                move_lower_numerator=n*D, move_lower_denominator=16*r)
