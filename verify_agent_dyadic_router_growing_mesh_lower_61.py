"""Actual growing-residue-mesh source on truncated Pratt plus odd routers.

Audits original-family parameters with exact large integers, and manageable
actual rank prefixes / every-gap binary crossing trajectories.  No gaps omitted.
"""

from collections import Counter

from verify_agent_budget_dyadic_router_poonen_limit_61 import routed_word


def largest_mesh(n, K):
    d = 1
    while 4 * d * d * 3 ** K <= n:
        d *= 2
    assert d * d * 3 ** K <= n < 4 * d * d * 3 ** K
    return d


def binary_inv(x):
    ones = inversions = 0
    for a in x:
        if a:
            ones += 1
        else:
            inversions += ones
    return inversions


def binary_pass(x, q):
    moves = 0
    if 2 * q >= len(x):
        for i in range(len(x) - q):
            if x[i] > x[i + q]:
                x[i], x[i + q] = x[i + q], x[i]
                moves += 1
        return moves
    for r in range(q):
        ones = zeros = 0
        for p in range(r, len(x), q):
            if x[p]:
                ones += 1
            else:
                zeros += 1
                moves += ones
        for j, p in enumerate(range(r, len(x), q)):
            x[p] = int(j >= zeros)
    return moves


def rank_of_position(p, n, d):
    block, residue = divmod(p, d)
    if residue < d // 2:
        return n // 2 + block * (d // 2) + residue
    return block * (d // 2) + residue - d // 2


def origin_of_rank(r, n, d):
    high = r >= n // 2
    ordinal = r - n // 2 if high else r
    block, slot = divmod(ordinal, d // 2)
    return block * d + slot + (0 if high else d // 2)


def actual_rank_pass(x, q):
    moves = crossing = 0
    n = len(x)
    for i in range(q, n):
        pos = i
        while pos >= q and x[pos - q] > x[pos]:
            crossing += (x[pos - q] >= n // 2) != (x[pos] >= n // 2)
            x[pos - q], x[pos] = x[pos], x[pos - q]
            pos -= q
            moves += 1
    return moves, crossing


def parameter_check(s, totals):
    A = 2 ** s
    n = 2 ** A
    K = A // s
    d = largest_mesh(n, K)
    beta = 64 * (n // d)
    gaps = routed_word(n, K)
    assert d >= 128 and beta <= n // 2
    assert d * 3 ** K <= n // d < beta
    drift = 0
    for q in gaps:
        if q < beta:
            continue
        if q % d:
            assert q + 1 & q == 0  # q=2^a-1.
            assert q % d == d - 1
            drift += (n - 1) // q
        else:
            assert q % d == 0
    assert 16 * drift < d
    assert 4 * d * d * 3 ** K > n
    totals['original_family_parameters'] += 1
    print(f'family s={s}, log2(n)={A}, K={K}, mesh log2(d)={d.bit_length()-1}, '
          f'prefix residue-step budget={drift}<d/16 certified')


def trajectory_check(n, K, totals):
    d = largest_mesh(n, K)
    assert n & (n - 1) == 0 and d >= 128
    beta = 64 * (n // d)
    gaps = list(reversed(routed_word(n, K)))
    prefix = [q for q in gaps if q >= beta]
    drift_bound = sum((n - 1) // q for q in prefix if q % d)
    assert 16 * drift_bound < d
    binary = [int(p % d < d // 2) for p in range(n)]
    ranks = [rank_of_position(p, n, d) for p in range(n)]
    assert sorted(ranks) == list(range(n))
    net_steps = [0] * n
    for q in prefix:
        old_positions = [0] * n
        for p, r in enumerate(ranks):
            old_positions[r] = p
        moves, crossings = actual_rank_pass(ranks, q)
        binary_crossings = binary_pass(binary, q)
        assert crossings == binary_crossings
        assert binary == [int(r >= n // 2) for r in ranks]
        for p, r in enumerate(ranks):
            delta = p - old_positions[r]
            assert delta % q == 0
            step = delta // q
            assert abs(step) <= (n - 1) // q
            if q % d:
                assert q % d == d - 1
                net_steps[r] -= step
            else:
                assert delta % d == 0
            assert (p - origin_of_rank(r, n, d) - net_steps[r]) % d == 0
        totals['actual_prefix_passes'] += 1
        totals['actual_prefix_moves'] += moves
    for p, r in enumerate(ranks):
        assert abs(net_steps[r]) <= drift_bound
        residue = p % d
        if d // 8 <= residue < 3 * d // 8:
            assert binary[p] == 1
        if 5 * d // 8 <= residue < 7 * d // 8:
            assert binary[p] == 0
    forced_high = sum(binary[p] for p in range(n // 2)
                      if d // 8 <= p % d < 3 * d // 8)
    forced_low = sum(1 - binary[p] for p in range(n // 2, n)
                     if 5 * d // 8 <= p % d < 7 * d // 8)
    assert forced_high == forced_low == n // 8
    inventory = binary_inv(binary)
    assert inventory >= n * n // 64
    tail_paid = 0
    previous = inventory
    for q in gaps:
        if q >= beta:
            continue
        crossing = binary_pass(binary, q)
        current = binary_inv(binary)
        assert previous - current == q * crossing
        previous = current
        tail_paid += crossing
        totals['all_gap_tail_passes'] += 1
    assert binary == [0] * (n // 2) + [1] * (n // 2)
    assert previous == 0
    assert beta * tail_paid >= inventory >= n * n // 64
    assert 4096 * tail_paid >= n * d
    totals['actual_source_trajectories'] += 1
    totals['tail_crossing_moves'] += tail_paid
    print(f'n={n}, K={K}, d={d}, beta={beta}, prefix steps<={drift_bound}, '
          f'entry binary inventory={inventory}, actual tail crossings={tail_paid}')


def main():
    totals = Counter()
    for s in range(5, 9):
        parameter_check(s, totals)
    for n, K in ((65536, 0), (65536, 1), (262144, 0), (262144, 1)):
        trajectory_check(n, K, totals)
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Actual original-family lower nd/4096 = n^(3/2-o(1))/constant; every smaller odd gap included in tail.')


if __name__ == '__main__':
    main()
