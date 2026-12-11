"""Fresh exact finite calibration of LA2, LA5 and exact call endpoints.

Does not write an audit, rerun old verifiers, or infer an asymptotic bound.
"""
from fractions import Fraction
from itertools import permutations
from random import Random


def footrule(a):
    return sum(abs(i - v) for i, v in enumerate(a))


def ordinary(a, g):
    used = set()
    moves = 0
    for i in range(g, len(a)):
        j = i
        while j >= g and a[j - g] > a[j]:
            assert not ({j - g, j} & used)
            used.update((j - g, j))
            a[j - g], a[j] = a[j], a[j - g]
            moves += 1
            j -= g
    return moves


def check(source, k):
    n = len(source)
    f0 = footrule(source)
    a = list(source)
    seen = set()
    bill = Fraction(0)
    moves = passes = 0

    def acquire(g):
        nonlocal bill, moves, passes
        if g >= n or g in seen:
            return
        acquire(2 * g)
        acquire(3 * g)
        assert all(a[i] < a[i + 2 * g] for i in range(n - 2 * g))
        assert all(a[i] < a[i + 3 * g] for i in range(n - 3 * g))
        f = footrule(a)
        w = ordinary(a, g)
        assert g * w <= f <= f0
        assert footrule(a) <= f
        bill += min(Fraction(n, 2), Fraction(f0, g))
        moves += w
        passes += 1
        seen.add(g)

    acquire(k)
    direct = list(source)
    for r in range(k):
        direct[r::k] = sorted(direct[r::k])
    assert a == direct
    assert moves <= bill
    assert moves <= Fraction(3 * f0, k)
    return passes, moves


if __name__ == "__main__":
    histories = passes = moves = 0
    for n in range(2, 8):
        for x in permutations(range(n)):
            for k in range(1, n):
                p, w = check(x, k)
                histories += 1
                passes += p
                moves += w
    rng = Random(1910195530)
    for n in (11, 17, 32, 65, 128):
        for _ in range(80):
            x = list(range(n))
            rng.shuffle(x)
            k = rng.randrange(1, n)
            p, w = check(x, k)
            histories += 1
            passes += p
            moves += w
    print({"histories": histories, "actual_helper_passes": passes,
           "actual_successes": moves,
           "status": "matching, exact output, first-moment helper bill PASS"})
