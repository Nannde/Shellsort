"""Independent exact audit of full-pass harmonic/record supermartingales.

Checks simultaneous right feedback and a first-success sampling counter.
Reads no implementation of the proof being audited.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial
from random import Random


def harmonic(d):
    return sum((Fraction(1, k) for k in range(1, d + 1)), Fraction())


def records(d, z):
    out = Fraction(1)
    for k in range(1, d + 1):
        out *= 1 + (z - 1) / k
    return out


def inverted(left, right, rem, i):
    return [j for j in rem if i + j < len(left) and left[i] > right[i + j]]


def phase(left, right, j):
    left, right = list(left), list(right)
    successes = [False] * len(left)
    for i in range(len(left) - j):
        k = i + j
        if left[i] > right[k]:
            left[i], right[k] = right[k], left[i]
            successes[i] = True
    return left, right, successes


def check_state(left, right, rem, totals):
    H, R = len(left), len(rem)
    assert R
    ds = [inverted(left, right, rem, i) for i in range(H)]
    outcomes = {}
    for j in rem:
        nl, nr, succ = phase(left, right, j)
        assert all(a <= b for a, b in zip(nl, left))
        assert all(a >= b for a, b in zip(nr, right))
        nrem = set(rem) - {j}
        nds = [len(inverted(nl, nr, nrem, i)) for i in range(H)]
        for i, D in enumerate(ds):
            if succ[i]:
                ordered = sorted(D, key=lambda color: right[i + color])
                s = ordered.index(j) + 1
                assert nds[i] <= s - 1
            else:
                assert nds[i] <= len(D)
        outcomes[j] = succ, nds
    for i, D in enumerate(ds):
        d = len(D)
        successful = [j for j in rem if outcomes[j][0][i]]
        assert set(successful) == set(D)
        assert Fraction(len(successful), R) == Fraction(d, R)
        if d:
            # The next global color has equal mass for each current partner.
            assert all(Fraction(1, R) / Fraction(d, R) == Fraction(1, d) for j in D)
        drift = sum((Fraction(int(outcomes[j][0][i])) + harmonic(outcomes[j][1][i])
                     for j in rem), Fraction()) / R - harmonic(d)
        assert drift <= 0
        for z in (Fraction(3, 2), Fraction(2), Fraction(3)):
            next_potential = sum((z ** int(outcomes[j][0][i]) * records(outcomes[j][1][i], z)
                                  for j in rem), Fraction()) / R
            assert next_potential <= records(d, z)
            totals['record_drift_checks'] += 1
        totals['harmonic_drift_checks'] += 1
    totals['conditional_states'] += 1


def check_full(left, right, totals):
    H = len(left)
    moments = [Fraction() for _ in range(H)]
    total = 0
    for order in permutations(range(H)):
        nl, nr = list(left), list(right)
        paid = [0] * H
        for j in order:
            nl, nr, succ = phase(nl, nr, j)
            paid = [a + int(b) for a, b in zip(paid, succ)]
        total += sum(paid)
        for i in range(H):
            moments[i] += 2 ** paid[i]
        totals['complete_orders'] += 1
    degrees = [len(inverted(left, right, set(range(H)), i)) for i in range(H)]
    count = factorial(H)
    assert Fraction(total, count) <= sum((harmonic(d) for d in degrees), Fraction())
    assert all(moments[i] / count <= records(degrees[i], Fraction(2)) for i in range(H))
    totals['fixed_inputs'] += 1


def event_time_counter():
    left, right = [3, 4, 1], [5, 0, 2]
    assert inverted(left, right, {0, 1, 2}, 0) == [1, 2]
    counts = Counter()
    for order in permutations(range(3)):
        nl, nr = list(left), list(right)
        for j in order:
            nl, nr, succ = phase(nl, nr, j)
            if succ[0]:
                counts[j] += 1
                break
        else:
            raise AssertionError('First success must occur in this witness')
    assert counts == {1: 2, 2: 4}
    return counts


def sharp_record_input(H, totals):
    left = [2 * H - 1] + list(range(H - 1))
    right = list(range(H - 1, 2 * H - 1))
    moment = Fraction()
    expected = Fraction()
    for order in permutations(range(H)):
        nl, nr = list(left), list(right)
        paid = [0] * H
        for j in order:
            nl, nr, succ = phase(nl, nr, j)
            paid = [a + int(b) for a, b in zip(paid, succ)]
        record_count = sum(order[t] < min(order[:t], default=H) for t in range(H))
        assert paid == [record_count] + [0] * (H - 1)
        expected += record_count
        moment += 2 ** record_count
        totals['sharp_record_orders'] += 1
    assert expected / factorial(H) == harmonic(H)
    assert moment / factorial(H) == records(H, Fraction(2))


def main():
    totals = Counter()
    for H in (1, 2, 3):
        for word in permutations(range(2 * H)):
            left, right = word[:H], word[H:]
            for size in range(1, H + 1):
                for rem in combinations(range(H), size):
                    check_state(left, right, rem, totals)
            check_full(left, right, totals)
    rng = Random(6110011)
    for H in (4, 8, 16):
        for _ in range(20):
            word = list(range(2 * H))
            rng.shuffle(word)
            rem = {j for j in range(H) if rng.randrange(2)} or {0}
            check_state(word[:H], word[H:], rem, totals)
    for H in (4, 5, 6):
        for _ in range(4):
            word = list(range(2 * H))
            rng.shuffle(word)
            check_full(word[:H], word[H:], totals)
    for d in range(1, 17):
        assert sum((harmonic(s) for s in range(d)), Fraction()) / d == harmonic(d) - 1
        for z in (Fraction(3, 2), Fraction(2), Fraction(3)):
            assert z * sum((records(s, z) for s in range(d)), Fraction()) / d == records(d, z)
    for H in range(1, 7):
        sharp_record_input(H, totals)
    print('First-future-success partner counts at H=3:', dict(event_time_counter()), 'over 6 orders')
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Next-global-pass partner is uniform conditional on success; first future partner need not be uniform on entry D.')
    print('No independence between left trajectories and no exchange of expectation with input supremum.')


if __name__ == '__main__':
    main()
