"""Exact rank-integral elimination for one genuine affine periodic history.

Mutable research tool, not a registered asymptotic result.  Histograms are
integers; no entropy tolerance is used to establish an identity.
"""
from collections import Counter
from math import log
from random import Random


def extended(x, r):
    turn, s = divmod(r, len(x))
    return x[s] + turn * len(x)


def projected_histogram(x, length):
    """Pool all q rank thresholds and all q spatial length-L windows."""
    q = len(x)
    assert 1 <= length <= q
    hist = Counter()
    for r in range(q):
        distance = length*q + x[r] - extended(x, r-length)
        assert distance > 0
        level, remainder = divmod(distance, q)
        hist[level] += q-remainder
        if remainder:
            hist[level+1] += remainder
    return +hist


def literal_histogram(x, length):
    q = len(x)
    hist = Counter()
    for rank in range(q):
        counts = [(rank-value+q-1)//q for value in x]
        chips = [2+counts[-1]-counts[0]]
        chips += [1+counts[r-1]-counts[r] for r in range(1,q)]
        assert min(chips) >= 0 and sum(chips) == q+1
        for r in range(q):
            hist[sum(chips[(r-j)%q] for j in range(length))] += 1
    return hist


def bank(x, length=1):
    q = len(x)
    return sum(m*n*log(n) for n,m in projected_histogram(x,length).items()
               if n)/(q*q*length)


def block_blowup(x, factor):
    return tuple(factor*v+j for v in x for j in range(factor))


def test():
    from scratch_root_periodic_entropy_fee import sample, held, matching_pass
    from itertools import permutations
    rng = Random(202610170901)
    sources = []
    for q in range(2,8):
        sources.extend(tuple(p) for p in permutations(range(q)))
    for q in (8,12,16,24,32,48,64):
        sources.extend(sample(q,rng) for _ in range(12))
    windows = passes = 0
    for x in sources:
        q = len(x)
        assert sorted(v%q for v in x) == list(range(q))
        assert held(x,q+1)
        lengths = range(1,q+1) if q<=12 else sorted({1,2,3,q//4,q//2,q-1,q})
        for length in lengths:
            assert projected_histogram(x,length) == literal_histogram(x,length)
            windows += 1
        if q>=8:
            for g in sorted({q+1, q+2, q*q//3, q*q//2+1}):
                if not (held(x,2*g) and held(x,3*g)):
                    continue
                y, fee = matching_pass(x,g)
                assert held(y,q+1)
                for length in lengths:
                    assert projected_histogram(y,length) == literal_histogram(y,length)
                    windows += 1
                passes += 1
    print(dict(sources=len(sources), integer_histogram_identities=windows,
               same_history_actual_passes=passes,
               scope='exact projection checks; no fee coercivity asserted'))


if __name__ == '__main__':
    test()
