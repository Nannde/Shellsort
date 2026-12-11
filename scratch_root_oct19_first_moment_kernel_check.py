"""Literal checks of FM2--3; no audit/registration outputs."""
from itertools import permutations
from fractions import Fraction
from random import Random
from scratch_root_oct19_runner_kernel_check import pratt


def check(x, k, m):
    n = len(x)
    f0 = sum(abs(i-a) for i, a in enumerate(x))
    a = list(x)
    word = pratt(m)
    interior = sum(3*h < m for h in word)
    boundary = [h for h in word if 3*h >= m]
    w = c = scans = nonmatching_boundary = 0
    held = set()
    for h in word:
        g = k*h
        if g >= n:
            continue
        f = sum(abs(i-v) for i, v in enumerate(a))
        assert f <= f0
        scans += n-g
        wg, sites, nonmatching = 0, set(), False
        for i in range(g, n):
            v, j = a[i], i
            while j >= g:
                c += 1
                if a[j-g] <= v:
                    break
                nonmatching |= j in sites or j-g in sites
                sites.update((j, j-g))
                a[j] = a[j-g]
                j -= g
                wg += 1
            a[j] = v
        assert g*wg <= 2*f
        if 3*h < m:
            assert not nonmatching
            assert 2*wg <= n
            assert 2*g in held or 2*g >= n
            assert 3*g in held or 3*g >= n
        else:
            nonmatching_boundary += nonmatching
        held.add(g)
        w += wg
    actual_bound = Fraction(n*interior, 2) + Fraction(2*f0, k)*sum(
        (Fraction(1, h) for h in boundary), Fraction())
    assert w <= actual_bound
    assert w+c+scans <= n*interior+Fraction(12*f0*len(boundary), k*m)+2*n*len(word)
    assert w <= c <= w+scans
    assert scans == sum(max(0, n-k*h) for h in word)
    for r in range(min(k, n)):
        assert a[r::k] == sorted(x[r::k])
    return nonmatching_boundary


if __name__ == '__main__':
    rng = Random(191019191)
    cases = nm = 0
    for n in range(1, 8):
        for x in permutations(range(n)):
            for k, m in ((1,2), (1,4), (1,7), (2,3), (2,6), (3,4), (n+1,2)):
                nm += check(x, k, m)
                cases += 1
    # Concentrated outliers exercise entries with a poor exponential cap
    # at their mean-displacement scale, as well as long actual runners.
    for n in (19, 64, 257, 1025):
        for _ in range(40):
            x = list(range(n))
            for __ in range(rng.randint(1, 12)):
                i, j = rng.sample(range(n), 2)
                x[i], x[j] = x[j], x[i]
            f = sum(abs(i-a) for i, a in enumerate(x))
            for k in (1, 2, 7, 31):
                m = max(2, (f+n*k-1)//(n*k))
                nm += check(x, k, m)
                cases += 1
    print({'actual_histories': cases, 'nonmatching_boundary_passes': nm,
           'status': 'first-moment cutoff, true interior parents, exact endpoint and ALL fees PASS'})
