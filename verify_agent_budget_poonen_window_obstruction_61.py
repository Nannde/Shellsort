"""Exact truncated-Pratt budget and Poonen-window obstruction audits.

Proof is infinite-family; finite cases check inequalities and normalization.
No actual-cost upper or universal rank-flag impossibility is asserted.
"""

from bisect import bisect_left
from collections import Counter
from fractions import Fraction


def word(n, K):
    gaps = set()
    three = 1
    for b in range(K + 1):
        q = three
        while q < n:
            gaps.add(q)
            q *= 2
        three *= 3
    return sorted(gaps)


def check(s, totals):
    A = 2 ** s
    n = 2 ** A
    K = A // s
    gaps = word(n, K)
    overhead = sum(n - q for q in gaps)
    assert 6 * s * overhead >= n * A * A
    assert s * overhead <= 2 * n * A * A
    assert overhead <= n * A * A
    assert gaps[0] == 1 and len(gaps) == len(set(gaps))
    assert (K + 1) ** (9 * (K + 1)) > n
    # Every factor-two window changes only at q or q/2.  Audit all real
    # windows through rational endpoints and representatives between them.
    bounds = {Fraction(2), Fraction(n, 2)}
    for q in gaps:
        for v in (Fraction(q), Fraction(q, 2)):
            if 2 <= v <= Fraction(n, 2):
                bounds.add(v)
    bounds = sorted(bounds)
    tests = bounds + [(a + b) / 2 for a, b in zip(bounds, bounds[1:])]
    for beta in tests:
        lo = bisect_left(gaps, beta)
        hi = bisect_left(gaps, 2 * beta)
        r = hi - lo
        assert r >= 2
        a1 = gaps[lo]
        assert a1 < 2 * beta
        b = 0
        while b < K and 3 ** (b + 1) <= beta:
            b += 1
        assert r >= b + 1
        assert r ** (9 * r) > a1
        totals['factor_two_windows'] += 1
    # Consecutive descending record ratios are bounded by 2 because all
    # binary powers below n are present.
    assert all(b <= 2 * a for a, b in zip(gaps, gaps[1:]))
    totals.update(families=1, distinct_gaps=len(gaps))
    print(f's={s}, log2(n)={A}, K={K}, gaps={len(gaps)}, '
          f'exact overhead/(n*log2(n)^2)={Fraction(overhead, n*A*A)}')


def nonredundant_audit(totals):
    for n, K in ((16, 2), (64, 2), (256, 3), (1024, 4)):
        gaps = word(n, K)
        for q in gaps:
            x = list(range(1, q + 1)) + [0] + list(range(q + 1, n))
            assert sorted(x) == list(range(n))
            for h in gaps:
                if h > q:
                    assert all(x[p] < x[p + h] for p in range(n - h))
            assert x[0] > x[q]
            totals['actual_nonredundancy_witnesses'] += 1


def main():
    totals = Counter()
    for s in range(5, 9):
        check(s, totals)
    nonredundant_audit(totals)
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Subtarget mandatory budget, no applicable factor-two Lemma-18 source, no removed redundant pass.')
    print('No actual-cost upper and no exclusion of stronger common-source/router constructions.')


if __name__ == '__main__':
    main()
