"""Actual threshold phase-union transport through near-half connectors.

Distinct-rank prefixes, stable auxiliary binary tags, all-gap tail payment,
and a fixed-source exact uniform-residue average. No asymptotic inference.
"""

from collections import Counter
from math import gcd

from verify_agent_budget_dyadic_router_poonen_limit_61 import routed_word
from verify_agent_dyadic_router_growing_mesh_lower_61 import (
    largest_mesh, rank_of_position, actual_rank_pass, binary_pass, binary_inv,
)


def signed_residue(q, d):
    r = q % d
    return r if 2 * r <= d else r - d


def tagged_pass(tags, high, q):
    crossings = 0
    for i in range(q, len(tags)):
        p = i
        while p >= q and high[tags[p-q]] > high[tags[p]]:
            tags[p-q], tags[p] = tags[p], tags[p-q]
            p -= q
            crossings += 1
    return crossings


def trajectory(n, K, offsets, totals, connector_base=None, beta_override=None):
    d = largest_mesh(n, K)
    beta = beta_override if beta_override is not None else 64 * (n // d)
    base = n // 2 if connector_base is None else connector_base
    connector_set = {base + c for c in offsets}
    G = min(connector_set)
    step_budget = (n - 1) // G
    assert all(G <= q < n for q in connector_set)
    original_gaps = set(routed_word(n, K))
    gaps = sorted(original_gaps | connector_set, reverse=True)
    prefix = [q for q in gaps if q >= beta]
    assert connector_set <= set(prefix)
    background = [q for q in prefix if q not in connector_set]
    D = sum(((n - 1) // q) * abs(signed_residue(q, d))
            for q in background)
    residues = [signed_residue(q, d) for q in connector_set]
    a = step_budget * max([0] + [-r for r in residues])
    b = step_budget * max([0] + residues)
    m = d // 2 - a - b - 2 * D
    assert m > 0
    scalar_D = D + sum(((n - 1) // q) * abs(signed_residue(q, d))
                       for q in connector_set)
    assert 16 * scalar_D > d
    high = [int(p % d < d // 2) for p in range(n)]
    tags = list(range(n))
    ranks = [rank_of_position(p, n, d) for p in range(n)]
    background_phase = [0] * n
    connector_phase = [0] * n
    connector_crossings = [0] * n
    for q in prefix:
        old = [0] * n
        for p, tag in enumerate(tags):
            old[tag] = p
        rank_moves, rank_crossings = actual_rank_pass(ranks, q)
        crossings = tagged_pass(tags, high, q)
        assert crossings == rank_crossings
        assert [high[tag] for tag in tags] == [int(r >= n // 2) for r in ranks]
        for p, tag in enumerate(tags):
            delta = p - old[tag]
            assert delta % q == 0
            k = delta // q
            assert abs(k) <= (n - 1) // q
            assert (k >= 0 if high[tag] else k <= 0)
            if q in connector_set:
                if k:
                    connector_crossings[tag] += abs(k)
                    assert connector_crossings[tag] <= step_budget
                    if step_budget == 1:
                        assert (old[tag] < n // 2 <= p if high[tag]
                                else p < n // 2 <= old[tag])
                    connector_phase[tag] += k * signed_residue(q, d)
            else:
                background_phase[tag] += k * signed_residue(q, d)
            assert abs(background_phase[tag]) <= D
            assert (p - tag - background_phase[tag] - connector_phase[tag]) % d == 0
        totals['actual_rank_prefix_moves'] += rank_moves
        totals['actual_rank_prefix_passes'] += 1
        totals['prefix_threshold_crossings'] += crossings
    binary = [high[tag] for tag in tags]
    for p in range(n):
        r = p % d
        if a + D <= r < d // 2 - b - D:
            assert binary[p] == 1
        if d // 2 + b + D <= r < d - a - D:
            assert binary[p] == 0
    M = (n // (2 * d)) * m
    assert sum(binary[:n // 2]) >= M
    assert sum(1-v for v in binary[n // 2:]) >= M
    inventory = binary_inv(binary)
    assert inventory >= M * M
    previous = inventory
    tail_paid = 0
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
    assert beta * tail_paid >= inventory >= M * M
    totals['actual_source_trajectories'] += 1
    totals['tail_crossing_moves'] += tail_paid
    totals['connector_tag_crossings'] += sum(connector_crossings)
    if step_budget > 1:
        totals['general_sumset_trajectories'] += 1
    if len(offsets) == 3:
        assert all(gcd(q, r) == 1 for q in connector_set
                   for r in connector_set if q != r)
        totals['pairwise_coprime_connector_cases'] += 1
    print(f'n={n}, K={K}, d={d}, connectors={len(connector_set)}, '
          f'step budget={step_budget}, background D={D}, scalar total D={scalar_D}, safe phases={m}, '
          f'actual entry Inv={inventory}, exact tail crossings={tail_paid}')


def reference_contraction(totals):
    n, d = 2048, 32
    y = [int(p % d < d // 2) for p in range(n)]
    actual = y.copy()
    defect_sum = 0
    for q in (n // 2 + d // 4, n // 2 - 1, n // 4 + 3, 65):
        reference = y.copy()
        binary_pass(reference, q)
        defect = sum(u != v for u, v in zip(reference, y)) // 2
        defect_sum += defect
        binary_pass(actual, q)
        mismatch = sum(u != v for u, v in zip(actual, y))
        assert mismatch <= 2 * defect_sum
        correlation = sum((2*u-1)*(2*v-1) for u, v in zip(y, actual))
        assert correlation == n - 2 * mismatch
        assert correlation >= n - 4 * defect_sum
        h = sum(actual[:n//2])
        assert h >= n//4 - mismatch//2
        assert binary_inv(actual) >= max(n//4-defect_sum, 0)**2
        totals['reference_correlation_passes'] += 1


def uniform_single_connector(totals):
    n, d = 16384, 128
    y = [int(p % d < d // 2) for p in range(n)]
    inv_sum = safe_square_sum = 0
    retained = 0
    for c in range(d):
        binary = y.copy()
        binary_pass(binary, n//2 + c)
        m = d//2 - abs(signed_residue(c, d))
        M = (n // (2*d)) * m
        inventory = binary_inv(binary)
        assert inventory >= M * M
        inv_sum += inventory
        safe_square_sum += m*m
        if m >= d//8:
            retained += 1
        totals['fixed_source_uniform_residue_cases'] += 1
    l = d // 2
    assert 3 * safe_square_sum == 2*l**3 + l
    assert 12*d*d * inv_sum >= n*n*(2*l**3+l)
    assert 48 * inv_sum >= d * n*n
    assert retained >= 3*d//4
    print(f'fixed-source uniform single connector: n={n}, d={d}, '
          f'actual Inv sum={inv_sum}, phases retaining N^2/256={retained}/{d}')


def main():
    totals = Counter()
    reference_contraction(totals)
    for n, K, offsets in (
        (65536, 0, (64,)),
        (65536, 0, (192,)),
        (65536, 0, (65, 67, 69)),
        (65536, 0, tuple(range(64, 96))),
        (262144, 1, (65, 67, 69)),
        (262144, 0, tuple(range(128, 160))),
    ):
        trajectory(n, K, offsets, totals)
    trajectory(16384, 0, (5, 7, 9), totals,
               connector_base=4096, beta_override=4096)
    uniform_single_connector(totals)
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))


if __name__ == '__main__':
    main()
