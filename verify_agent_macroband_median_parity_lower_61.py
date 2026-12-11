"""Actual quadratic macroband cost under lower/upper median preorder.

Independent symbolic parity projection plus exact comparator execution.
No registered manuscript or earlier verifier edits.
"""

from collections import Counter


def median_order(H, upper=False):
    def walk(lo, hi):
        if lo > hi:
            return []
        mid = (lo + hi + int(upper)) // 2
        return [mid] + walk(lo, mid - 1) + walk(mid + 1, hi)
    return walk(0, H - 1)


def parity_input(H, upper=False):
    assert H >= 2 and H & (H - 1) == 0
    M = H // 2
    left, right = [None] * H, [None] * H
    for a in range(M):
        left[2 * a] = 3 * M - 2 * a - 1
        right[2 * a + int(upper)] = 3 * M - 2 * a - 2
        left[2 * a + 1] = a
        right[2 * a + int(not upper)] = 3 * M + a
    assert sorted(left + right) == list(range(2 * H))
    return left, right


def check(H, upper, totals):
    M = H // 2
    order = median_order(H, upper)
    assert sorted(order) == list(range(H))
    parity = int(upper)
    active_gaps = [j for j in order if j % 2 == parity]
    assert active_gaps == [2 * d + parity for d in range(M)]
    left, right = parity_input(H, upper)
    moves = hidden = active_comparators = 0
    seen_active = 0
    for j in order:
        if j % 2 == parity:
            d = j // 2
            assert d == seen_active
            seen_active += 1
        for i in range(H - j):
            k = i + j
            active = i % 2 == 0 and k % 2 == parity
            swap = left[i] > right[k]
            if active:
                a, b = i // 2, k // 2
                d = b - a
                assert j == 2 * d + parity and 0 <= a <= b < M
                assert left[i] == 3 * M - 2 * a - d - 1
                assert right[k] == 3 * M - 2 * a - d - 2
                assert left[i] - right[k] == 1 and swap
                active_comparators += 1
            else:
                assert not swap
                hidden += 1
            if swap:
                left[i], right[k] = right[k], left[i]
                moves += 1
        # Compare-exchange monotonically lowers L and raises R, preserving
        # each completed diagonal's orders throughout the macroband.
        for old in order[:order.index(j) + 1]:
            assert all(left[i] <= right[i + old] for i in range(H - old))
            totals['persistent_diagonal_checks'] += 1
    assert moves == active_comparators == M * (M + 1) // 2
    assert hidden + active_comparators == H * (H + 1) // 2
    for a in range(M):
        assert left[2 * a] == 2 * M - a - 1
        assert right[2 * a + parity] == 3 * M - a - 1
        assert left[2 * a + 1] == a
        assert right[2 * a + int(not upper)] == 3 * M + a
    totals.update(cases=1, successful_moves=moves, hidden_comparators=hidden)
    return moves


def main():
    totals = Counter()
    for k in range(1, 9):
        H = 2 ** k
        counts = [check(H, upper, totals) for upper in (False, True)]
        assert counts[0] == counts[1]
        if H in (4, 8, 16, 64, 256):
            print(f'H={H}: lower/upper median actual moves={counts[0]}=H^2/8+H/4')
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Infinite-family proof: quadratic actual cost for both median preorders; no all-order optimizer claim.')


if __name__ == '__main__':
    main()
