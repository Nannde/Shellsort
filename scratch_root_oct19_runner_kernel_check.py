"""Fresh literal checks of RK. No registered lab or audit is touched."""
from itertools import permutations
from math import exp
from random import Random


def run(a, word):
    a = list(a)
    moves = comparisons = scans = 0
    nonmatching = False
    for g in word:
        if g >= len(a):
            continue
        scans += len(a) - g
        touched = set()
        for i in range(g, len(a)):
            v, j = a[i], i
            while j >= g:
                comparisons += 1
                if a[j-g] <= v:
                    break
                if j in touched or j-g in touched:
                    nonmatching = True
                touched.update((j, j-g))
                a[j] = a[j-g]
                j -= g
                moves += 1
            a[j] = v
    assert moves <= comparisons <= moves + scans
    return a, moves, comparisons, scans, nonmatching


def pratt(m):
    gaps = set()
    u = 1
    while u < m:
        v = u
        while v < m:
            gaps.add(v)
            v *= 3
        u *= 2
    return sorted(gaps, reverse=True)


def check(x, k):
    n = len(x)
    ds = [abs(i-a) for i, a in enumerate(x)]
    es = []
    for r in range(min(k, n)):
        row = x[r::k]
        ranks = {a: ell for ell, a in enumerate(sorted(row))}
        es.extend(abs(j-ranks[a]) for j, a in enumerate(row))
    for p in (1, 2, 3, 4):
        assert k**p * sum(e**p for e in es) <= 2**p * sum(d**p for d in ds)
    for scale in (1, 3, max(1, n//3)):
        local_scale = max(1, scale/k)
        lhs = sum(exp(e/(2*local_scale)) for e in es)
        rhs = sum(exp(d/scale) for d in ds)
        assert lhs <= rhs*(1+1e-12)


if __name__ == '__main__':
    rng = Random(191019111)
    cases = histories = nonmatching = 0
    for n in range(1, 8):
        for x in permutations(range(n)):
            for k in range(1, n+2):
                check(x, k)
                cases += 1
    # The actual runners are deliberately often LONGER than the finite seed.
    # The output must still equal one full K-sort, with real comparison fees.
    for n in (17, 48, 129, 257):
        for m in (2, 4, 7, 12):
            word = pratt(m)
            for k in (1, 2, 3, 7, 19, n+1):
                for _ in range(12):
                    x = list(range(n))
                    # Include both highly localized and completely general entries.
                    width = rng.choice((2, 5, 11, n))
                    for b in range(0, n, width):
                        part = x[b:b+width]
                        rng.shuffle(part)
                        x[b:b+width] = part
                    check(x, k)
                    actual, w, c, b, nm = run(x, [k*g for g in word])
                    direct, _, _, _, _ = run(x, [k])
                    assert actual == direct
                    assert b == sum(max(0, n-k*g) for g in word)
                    assert b <= n*len(word)
                    nonmatching += nm
                    histories += 1
    assert nonmatching > 0
    print({'rank_normalizations': cases, 'literal_short_kernel_histories': histories,
           'genuinely_nonmatching_histories': nonmatching,
           'status': 'moments, aggregate exponential, exact K-output and paid scans PASS'})
