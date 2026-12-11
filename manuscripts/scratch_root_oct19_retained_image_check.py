"""Independent finite checks of retained-image transfer; no frozen outputs."""
from itertools import permutations
from fractions import Fraction
from random import Random


def run(x, word):
    a, w = list(x), 0
    for g in word:
        for i in range(g, len(a)):
            v, j = a[i], i
            while j >= g and a[j-g] > v:
                a[j] = a[j-g]
                j -= g
                w += 1
            a[j] = v
    return a, w


def held(x, orders):
    return all(x[i] < x[i+g] for g in orders for i in range(len(x)-g))


def metric(x, y):
    loc = {a:i for i, a in enumerate(x)}
    p = [y[loc[a]] for a in range(len(x))]
    return sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))


def repair(x, m, s):
    block = lambda a: (a-s)//m
    bad = [i for i, a in enumerate(x) if block(i) != block(a)]
    y = list(x)
    for i, a in zip(bad, sorted(x[i] for i in bad)):
        y[i] = a
    return y, block


if __name__ == '__main__':
    rng = Random(191019161)
    families = ((2,), (3,), (2, 3), (3, 4), (4, 5))
    words = ((1,), (3, 1), (2, 1), (5, 3, 4, 2, 1), (4, 2), (2, 3, 1, 2))
    seeds = {}
    for m in (5, 6):
        for ss in families:
            inputs = [x for x in permutations(range(m)) if held(x, ss)]
            for word in words:
                seeds[m, ss, word] = max(run(x, word)[1] for x in inputs)
    bounds = closures = adjacent = 0
    for n in range(2, 8):
        for source in permutations(range(n)):
            h = max(abs(i-a) for i, a in enumerate(source))
            for ss in families:
                if not held(source, ss):
                    continue
                for m in (5, 6):
                    if 2*h >= m:
                        continue
                    for word in words:
                        actual = run(source, word)[1]
                        a = seeds[m, ss, word]
                        assert actual <= Fraction(n*a, m-2*h)
                        bounds += 1
                    for s in range(m):
                        y, block = repair(source, m, s)
                        z = run(y, ss)[0]
                        assert held(z, ss)
                        assert all(block(i) == block(a) for i, a in enumerate(z))
                        def color(a):
                            for b in range(s-m*((n+m)//m+2), n+m+h+1, m):
                                if b-h <= a < b+h:
                                    return ('band', b)
                            return ('single', a)
                        assert [color(a) for a in source] == [color(a) for a in z]
                        closures += 1
            # Check the actual metric contraction, not a physical-Kendall substitute.
            for a in range(n-1):
                y = tuple(a+1 if v == a else a if v == a+1 else v for v in source)
                for g in (1, 2, 3, 5):
                    xx = run(source, (g,))[0]
                    yy = run(y, (g,))[0]
                    assert metric(xx, yy) <= 1
                    adjacent += 1
    quotient = 0
    for n in (17, 31, 60):
        for _ in range(100):
            ss = rng.choice(families)
            x = list(range(n)); rng.shuffle(x)
            x = run(x, ss)[0]
            # Explicitly include the vacuously held tail in the semigroup.
            support = [False]*n
            support[0] = True
            for i in range(1, n):
                support[i] = any(i >= g and support[i-g] for g in ss)
            for g in (1, 2, 3, 5, 9):
                holes = sum(not support[g*k] for k in range(1, (n-1)//g+1))
                for r in range(min(g, n)):
                    row = x[r::g]
                    rank = {a:j for j, a in enumerate(sorted(row))}
                    assert all(abs(j-rank[a]) <= holes for j, a in enumerate(row))
                quotient += 1
    print({'conditional_hard_transfer_histories': bounds,
           'color_preserving_retained_reference_closures': closures,
           'adjacent_numeric_contraction_cases': adjacent,
           'actual_quotient_hole_displacement_cases': quotient,
           'status': 'conditional image, real closure and quotient scopes PASS'})
