"""Fresh exact whole-prefix checks of CM. No frozen artifacts are changed."""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from random import Random


def inv(a):
    return sum(a[i] > a[j] for i in range(len(a)) for j in range(i+1, len(a)))


def distance(x, y):
    # Left adjacent NUMERIC generators: relative relabelling y o x^{-1}.
    ix = [0]*len(x)
    for i, a in enumerate(x):
        ix[a] = i
    return inv([y[ix[a]] for a in range(len(x))])


def gap_sort(x, g):
    a = list(x)
    for r in range(min(g, len(a))):
        a[r::g] = sorted(a[r::g])
    return tuple(a)


def partition(n, q):
    z = Fraction(1)
    for j in range(1, n+1):
        z *= sum(q**k for k in range(j))
    return z


def check(n, x0, word, q):
    inputs = list(permutations(range(n)))
    original_weight = [q**distance(x0, z) for z in inputs]
    images = inputs[:]
    actual = x0
    bank = partition(n, q*q)
    assert sum(q**(2*distance(x0, z)) for z in inputs) == bank
    checks = 0
    for g in word:
        # Build the actual pushed prior independently, rather than resetting it.
        pushed = defaultdict(Fraction)
        for z, w in zip(images, original_weight):
            pushed[z] += w
        before = sum(w*q**distance(actual, z) for z, w in pushed.items())
        next_actual = gap_sort(actual, g)
        moment = Fraction(0)
        for z, w in pushed.items():
            old_d = distance(actual, z)
            new_d = distance(next_actual, gap_sort(z, g))
            assert new_d <= old_d
            moment += w*q**old_d*q**(new_d-old_d)
            checks += 1
        images = [gap_sort(z, g) for z in images]
        after = sum(w*q**distance(next_actual, z)
                    for z, w in zip(images, original_weight))
        assert moment == after
        assert before <= after <= partition(n, q)
        assert after <= bank*2**max(0, n-1)
        actual = next_actual
    assert actual == tuple(range(n))
    assert all(z == actual for z in images)
    assert after == partition(n, q)
    return checks


if __name__ == '__main__':
    rng = Random(191019222)
    histories = checks = 0
    for n in range(2, 8):
        for trial in range(4):
            x = list(range(n))
            rng.shuffle(x)
            # Arbitrary order, repeats, and nonmatching complete insertions.
            word = [rng.randrange(1, n+2) for _ in range(7)] + [1]
            q = (Fraction(1, 2), Fraction(2, 3))[trial % 2]
            checks += check(n, tuple(x), word, q)
            histories += 1
    print({'histories': histories, 'pushed_state_contractions': checks,
           'exact_rational': True, 'frozen_artifacts_touched': False})
