"""Budget-local-source obstruction with gcd-breaking dyadic routers.

Exact factor-two threshold/factor-four gcd and actual parity-source audits.
No worst-cost upper asserted.
"""

from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import gcd

from verify_agent_budget_poonen_window_obstruction_61 import word


def routed_word(n, K):
    A = n.bit_length() - 1
    assert n == 2 ** A
    return sorted(set(word(n, K)) | {2 ** a - 1 for a in range(2, A)})


def real_window_tests(gaps, n, ratio):
    bounds = {Fraction(2), Fraction(n, ratio)}
    for q in gaps:
        for v in (Fraction(q), Fraction(q, ratio)):
            if 2 <= v <= Fraction(n, ratio):
                bounds.add(v)
    bounds = sorted(bounds)
    return bounds + [(a + b) / 2 for a, b in zip(bounds, bounds[1:])]


def check(s, totals):
    A = 2 ** s
    n = 2 ** A
    K = A // s
    base = word(n, K)
    gaps = routed_word(n, K)
    B = sum(n - q for q in gaps)
    assert 6 * s * B >= n * A * A
    assert s * B <= 3 * n * A * A
    assert B <= n * A * A
    assert 3 ** K < n // 2 - 1
    assert all(q % 2 == 0 for q in gaps if q > n // 2 - 1)
    for beta in real_window_tests(gaps, n, 2):
        lo, hi = bisect_left(gaps, beta), bisect_left(gaps, 2 * beta)
        r, a1 = hi - lo, gaps[lo]
        assert r >= 2 and r ** (9 * r) > a1
        totals['threshold_window_audits'] += 1
    for beta in real_window_tests(gaps, n, 4):
        lo, hi = bisect_left(gaps, beta), bisect_left(gaps, 4 * beta)
        assert reduce(gcd, gaps[lo:hi]) == 1
        p = 4
        while p < beta + 1:
            p *= 2
        assert beta <= p - 1 < p < 4 * beta
        assert p in gaps and p - 1 in gaps
        totals['coprime_window_audits'] += 1
    assert all(b <= 2 * a for a, b in zip(gaps, gaps[1:]))
    totals.update(families=1, gaps=len(gaps), added_routers=len(set(gaps) - set(base)))
    print(f's={s}, log2(n)={A}, K={K}, gaps={len(gaps)}, '
          'exact n*A^2/(6s) <= mandatory budget <= 3*n*A^2/s certified')


def insertion_pass(x, q):
    moves = crosses = 0
    for i in range(q, len(x)):
        key = x[i]
        pos = i
        while pos >= q and x[pos - q] > key:
            predecessor = x[pos - q]
            crosses += (predecessor >= len(x) // 2) != (key >= len(x) // 2)
            x[pos] = predecessor
            pos -= q
            moves += 1
        x[pos] = key
    return moves, crosses


def parity_source_audit(n, K, totals):
    m, h = n // 2, n // 2 - 1
    assert n >= 16 and 3 ** K < h
    gaps = routed_word(n, K)
    # A distinct-rank refinement of the alternating binary source.
    x = [m + i // 2 if i % 2 == 0 else i // 2 for i in range(n)]
    crosses = Counter()
    actual_moves = 0
    for q in reversed(gaps):
        moves, cross = insertion_pass(x, q)
        actual_moves += moves
        crosses[q] = cross
        if q == h:
            assert moves == cross == n // 4 + 1
            binary = [int(a >= m) for a in x]
            assert binary == [0] * (m - 1) + [1, 0] + [1] * (m - 1)
    assert {q: c for q, c in crosses.items() if c} == {h: n // 4 + 1, 1: 1}
    assert x == list(range(n))
    assert sum(crosses.values()) == n // 4 + 2
    totals['actual_parity_trajectories'] += 1
    totals['cross_threshold_moves'] += sum(crosses.values())
    print(f'parity source n={n}, K={K}: cross-threshold moves={sum(crosses.values())}; '
          f'total distinct-rank moves={actual_moves} (no total-cost upper claimed)')


def main():
    totals = Counter()
    for s in range(5, 9):
        check(s, totals)
    for n, K in ((16, 1), (32, 2), (64, 2), (128, 3), (256, 4), (512, 4)):
        parity_source_audit(n, K, totals)
        for q in routed_word(n, K):
            witness = list(range(1, q + 1)) + [0] + list(range(q + 1, n))
            assert all(witness[p] < witness[p + h]
                       for h in routed_word(n, K) if h > q for p in range(n - h))
            assert witness[0] > witness[q]
            totals['nonredundancy_witnesses'] += 1
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Formal Lemma-18/gcd local-source limits and a cheaply paid common parity reserve; no universal source impossibility.')


if __name__ == '__main__':
    main()
