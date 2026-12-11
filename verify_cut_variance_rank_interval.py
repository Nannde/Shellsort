#!/usr/bin/env python3
"""Exhaustive verifier for Reports 71--77, 90, and 95.

Checks the finite binary divisor absorption/cut-variance identities and the
rank-threshold interval bounds used by the structured permutation lift.
All arithmetic identities are evaluated exactly with Fraction.
"""

from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction


def gap_sort(values: tuple[int, ...], gap: int) -> tuple[int, ...]:
    out = list(values)
    for residue in range(gap):
        positions = list(range(residue, len(values), gap))
        sorted_values = sorted(values[i] for i in positions)
        for i, value in zip(positions, sorted_values):
            out[i] = value
    return tuple(out)


def gap_sort_with_moves(values: tuple[int, ...], gap: int) -> tuple[tuple[int, ...], int]:
    return gap_sort(values, gap), chain_inversions(values, gap)


def direct_sum(
    left: tuple[int, ...], right: tuple[int, ...]
) -> tuple[int, ...]:
    return left + tuple(len(left) + value for value in right)


def binary_area(bits: tuple[int, ...]) -> int:
    ones = 0
    area = 0
    for bit in bits:
        if bit:
            ones += 1
        else:
            area += ones
    return area


def chain_inversions(values: tuple[int, ...], gap: int) -> int:
    total = 0
    for residue in range(gap):
        chain = values[residue::gap]
        for i, left in enumerate(chain):
            total += sum(left > right for right in chain[i + 1 :])
    return total


def interval_count_for_value(bits: tuple[int, ...], value: int) -> int:
    count = 0
    previous = 1 - value
    for bit in bits:
        if bit == value and previous != value:
            count += 1
        previous = bit
    return count


def cuts(bits: tuple[int, ...], gap: int) -> tuple[int, ...]:
    return tuple(
        residue + gap * sum(bits[i] == 0 for i in range(residue, len(bits), gap))
        for residue in range(gap)
    )


def variance(values: tuple[int, ...]) -> Fraction:
    mean = Fraction(sum(values), len(values))
    return sum((Fraction(value) - mean) ** 2 for value in values) / len(values)


def divisors(value: int) -> list[int]:
    return [candidate for candidate in range(1, value + 1) if value % candidate == 0]


def verify_binary(maximum_n: int) -> dict[str, int]:
    counts = {
        "words": 0,
        "absorption": 0,
        "cut_area": 0,
        "interval_area": 0,
        "conditional_cuts": 0,
        "conditional_variance": 0,
    }
    for n in range(1, maximum_n + 1):
        for bits in itertools.product((0, 1), repeat=n):
            counts["words"] += 1
            zero_intervals = interval_count_for_value(bits, 0)
            for gap in range(1, n + 1):
                sorted_gap = gap_sort(bits, gap)
                gap_cuts = cuts(bits, gap)
                expected_area = variance(gap_cuts) / 2 - Fraction(gap * gap - 1, 24)
                assert expected_area.denominator == 1
                assert binary_area(sorted_gap) == expected_area.numerator
                counts["cut_area"] += 1

                assert binary_area(sorted_gap) <= (zero_intervals + 1) ** 2 * gap * gap
                counts["interval_area"] += 1

                for small_gap in divisors(gap):
                    assert gap_sort(sorted_gap, small_gap) == gap_sort(bits, small_gap)
                    counts["absorption"] += 1

                    quotient = gap // small_gap
                    direct_small_cuts = cuts(bits, small_gap)
                    averaged_cuts = tuple(
                        sum(gap_cuts[s + t * small_gap] for t in range(quotient)) // quotient
                        - (gap - small_gap) // 2
                        for s in range(small_gap)
                    )
                    # When g-h is odd, the two half-integers cancel before Q is formed.
                    averaged_cuts_exact = tuple(
                        Fraction(
                            sum(gap_cuts[s + t * small_gap] for t in range(quotient)),
                            quotient,
                        )
                        - Fraction(gap - small_gap, 2)
                        for s in range(small_gap)
                    )
                    assert all(value.denominator == 1 for value in averaged_cuts_exact)
                    assert tuple(value.numerator for value in averaged_cuts_exact) == direct_small_cuts
                    # Keep the integer fast-path variable live as an extra parity check when valid.
                    if (gap - small_gap) % 2 == 0:
                        assert averaged_cuts == direct_small_cuts
                    counts["conditional_cuts"] += 1

                    fiber_variance = sum(
                        variance(tuple(gap_cuts[s + t * small_gap] for t in range(quotient)))
                        for s in range(small_gap)
                    ) / small_gap
                    right = fiber_variance / 2 - Fraction(
                        gap * gap - small_gap * small_gap, 24
                    )
                    left = binary_area(sorted_gap) - binary_area(gap_sort(bits, small_gap))
                    assert right == left
                    assert left == small_gap * chain_inversions(sorted_gap, small_gap)
                    counts["conditional_variance"] += 1
    return counts


def threshold_intervals(permutation: tuple[int, ...]) -> tuple[int, ...]:
    n = len(permutation)
    result = []
    for threshold in range(n + 1):
        bits = tuple(value < threshold for value in permutation)
        result.append(interval_count_for_value(bits, True))
    return tuple(result)


def footrule(permutation: tuple[int, ...]) -> int:
    positions = [0] * len(permutation)
    for position, value in enumerate(permutation):
        positions[value] = position
    return sum(abs(position - value) for value, position in enumerate(positions))


def largest_power_of_two_at_most(value: int) -> int:
    return 1 << (value.bit_length() - 1)


def verify_permutations(maximum_n: int) -> dict[str, int]:
    counts = {
        "permutations": 0,
        "rank_positions": 0,
        "footrule": 0,
        "chain_inversions": 0,
        "dyadic_step": 0,
        "downward_variation": 0,
        "dyadic_passes": 0,
    }
    for n in range(1, maximum_n + 1):
        identity = tuple(range(n))
        for permutation in itertools.permutations(range(n)):
            counts["permutations"] += 1
            complexities = threshold_intervals(permutation)
            radii = tuple(value + 1 for value in complexities)
            integrated = sum(max(radii[value], radii[value + 1]) for value in range(n))

            left = sum(complexities[1:n])
            right = n - 1 - permutation[0] + sum(
                max(permutation[i - 1] - permutation[i], 0) for i in range(1, n)
            )
            assert left == right
            counts["downward_variation"] += 1

            for gap in range(1, n + 1):
                sorted_gap = gap_sort(permutation, gap)
                positions = [0] * n
                for position, value in enumerate(sorted_gap):
                    positions[value] = position
                for value, position in enumerate(positions):
                    assert value - position <= gap * radii[value]
                    assert position - value <= gap * radii[value + 1]
                    counts["rank_positions"] += 1
                assert footrule(sorted_gap) <= gap * integrated
                counts["footrule"] += 1

                for small_gap in range(1, n + 1):
                    assert chain_inversions(sorted_gap, small_gap) * small_gap <= 2 * footrule(
                        sorted_gap
                    )
                    counts["chain_inversions"] += 1
                if gap % 2 == 0:
                    small_gap = gap // 2
                    assert chain_inversions(sorted_gap, small_gap) <= 4 * integrated
                    counts["dyadic_step"] += 1

            if n >= 2:
                gap = largest_power_of_two_at_most(n // 2)
                state = permutation
                first = True
                while True:
                    moves = chain_inversions(state, gap)
                    if first:
                        assert moves <= 3 * n
                        first = False
                    else:
                        assert moves <= 4 * integrated
                    state = gap_sort(state, gap)
                    counts["dyadic_passes"] += 1
                    if gap == 1:
                        break
                    gap //= 2
                assert state == identity
    return counts


def threshold_residue_counts(
    permutation: tuple[int, ...], gap: int
) -> tuple[tuple[int, ...], ...]:
    counts = [0] * gap
    positions = [0] * len(permutation)
    for position, value in enumerate(permutation):
        positions[value] = position
    rows = [tuple(counts)]
    for value in range(len(permutation)):
        counts[positions[value] % gap] += 1
        rows.append(tuple(counts))
    return tuple(rows)


def psi(value: int) -> int:
    return value * (value - 1) // 2


def rank_tree_node_charge(
    permutation: tuple[int, ...], gap: int, lower: int, middle: int, upper: int
) -> int:
    total = 0
    for residue in range(gap):
        chain = permutation[residue::gap]
        for i, high in enumerate(chain):
            if not middle <= high < upper:
                continue
            total += sum(lower <= low < middle for low in chain[i + 1 :])
    return total


def rectangle_le(p: int, q: int, s: int, t: int) -> int:
    return sum(1 for i in range(p, q) for j in range(s, t) if i <= j)


def rectangle_lt(p: int, q: int, s: int, t: int) -> int:
    return sum(1 for i in range(p, q) for j in range(s, t) if i < j)


def verify_rank_coarea(maximum_n: int) -> dict[str, int]:
    counts = {"states": 0, "residue_pairs": 0, "node_windows": 0}
    for n in range(1, maximum_n + 1):
        for permutation in itertools.permutations(range(n)):
            for gap in range(1, n + 1):
                state = gap_sort(permutation, gap)
                rows = threshold_residue_counts(state, gap)
                for small_gap in divisors(gap):
                    counts["states"] += 1
                    coarea = 0
                    for a in range(gap):
                        for b in range(a + 1, gap):
                            if a % small_gap != b % small_gap:
                                continue
                            path = tuple(psi(row[a] - row[b]) for row in rows)
                            positive = sum(
                                max(path[t + 1] - path[t], 0) for t in range(n)
                            )
                            assert positive * 2 == sum(
                                abs(path[t + 1] - path[t]) for t in range(n)
                            )
                            coarea += positive
                            counts["residue_pairs"] += 1
                    assert coarea == chain_inversions(state, small_gap)

                    for lower in range(n):
                        for middle in range(lower + 1, n):
                            for upper in range(middle + 1, n + 1):
                                formula = 0
                                for a in range(gap):
                                    for b in range(a + 1, gap):
                                        if a % small_gap != b % small_gap:
                                            continue
                                        la, ma, ua = rows[lower][a], rows[middle][a], rows[upper][a]
                                        lb, mb, ub = rows[lower][b], rows[middle][b], rows[upper][b]
                                        formula += rectangle_le(ma, ua, lb, mb)
                                        formula += rectangle_lt(mb, ub, la, ma)
                                assert formula == rank_tree_node_charge(
                                    state, small_gap, lower, middle, upper
                                )
                                counts["node_windows"] += 1
    return counts


def arithmetic_phi(gap: int, next_gap: int, a: int, b: int, m: int) -> int:
    total = 0
    for d in range(abs(m) + 1):
        if d >= 0 and (-gap * d - (b - a)) % next_gap == 0:
            total += max(-m - d, 0)
        if d >= 1 and (gap * d - (b - a)) % next_gap == 0:
            total += max(m - d, 0)
    return total


def node_charge_arbitrary(
    permutation: tuple[int, ...], next_gap: int, lower: int, middle: int, upper: int
) -> int:
    return rank_tree_node_charge(permutation, next_gap, lower, middle, upper)


def verify_arbitrary_rank_coarea(maximum_n: int) -> dict[str, int]:
    counts = {
        "transitions": 0,
        "residue_pairs": 0,
        "node_windows": 0,
        "cut_transfers": 0,
    }
    for n in range(1, maximum_n + 1):
        for permutation in itertools.permutations(range(n)):
            for gap in range(1, n + 1):
                state = gap_sort(permutation, gap)
                rows = threshold_residue_counts(state, gap)
                for next_gap in range(1, n + 1):
                    next_state = gap_sort(state, next_gap)
                    direct_next_rows = threshold_residue_counts(next_state, next_gap)
                    delta = math.gcd(gap, next_gap)
                    reduced_period = next_gap // delta
                    reduced_gap = gap // delta
                    inverse = 0 if reduced_period == 1 else pow(
                        reduced_gap, -1, reduced_period
                    )
                    for threshold, row in enumerate(rows):
                        transferred = []
                        for target in range(next_gap):
                            total = 0
                            for residue, amount in enumerate(row):
                                difference = target - residue
                                if difference % delta:
                                    continue
                                first = 0 if reduced_period == 1 else (
                                    inverse * (difference // delta)
                                ) % reduced_period
                                if amount > first:
                                    total += 1 + (amount - 1 - first) // reduced_period
                            transferred.append(total)
                        assert tuple(transferred) == direct_next_rows[threshold]
                        counts["cut_transfers"] += 1

                    coarea = 0
                    for a in range(gap):
                        for b in range(a + 1, gap):
                            path = tuple(
                                arithmetic_phi(gap, next_gap, a, b, row[a] - row[b])
                                for row in rows
                            )
                            positive = sum(
                                max(path[t + 1] - path[t], 0) for t in range(n)
                            )
                            assert positive * 2 == sum(
                                abs(path[t + 1] - path[t]) for t in range(n)
                            )
                            coarea += positive
                            counts["residue_pairs"] += 1
                    assert coarea == chain_inversions(state, next_gap)
                    counts["transitions"] += 1

                    for lower in range(n):
                        for middle in range(lower + 1, n):
                            for upper in range(middle + 1, n + 1):
                                formula = 0
                                for a in range(gap):
                                    for b in range(a + 1, gap):
                                        la, ma, ua = rows[lower][a], rows[middle][a], rows[upper][a]
                                        lb, mb, ub = rows[lower][b], rows[middle][b], rows[upper][b]
                                        formula += sum(
                                            1
                                            for i in range(ma, ua)
                                            for j in range(lb, mb)
                                            if i <= j
                                            and (gap * (i - j) - (b - a)) % next_gap == 0
                                        )
                                        formula += sum(
                                            1
                                            for j in range(mb, ub)
                                            for i in range(la, ma)
                                            if j < i
                                            and (gap * (i - j) - (b - a)) % next_gap == 0
                                        )
                                assert formula == node_charge_arbitrary(
                                    state, next_gap, lower, middle, upper
                                )
                                counts["node_windows"] += 1
    return counts


def additive_closure(gaps: tuple[int, ...], n: int) -> tuple[bool, ...]:
    reachable = [False] * n
    reachable[0] = True
    for value in range(n):
        if not reachable[value]:
            continue
        for gap in gaps:
            if value + gap < n:
                reachable[value + gap] = True
    return tuple(reachable)


def poset_bellman_max(closure: tuple[bool, ...], target: int) -> int:
    n = len(closure)
    predecessors = []
    for v in range(n):
        mask = 0
        for u in range(v):
            if closure[v - u]:
                mask |= 1 << u
        predecessors.append(mask)
    minus_inf = -10**9
    dp = [minus_inf] * (1 << n)
    dp[0] = 0
    for mask in range(1 << n):
        if dp[mask] == minus_inf:
            continue
        for v in range(n):
            if mask & (1 << v) or predecessors[v] & ~mask:
                continue
            gain = sum(
                1
                for u in range(v)
                if u % target == v % target and not (mask & (1 << u))
            )
            new_mask = mask | (1 << v)
            dp[new_mask] = max(dp[new_mask], dp[mask] + gain)
    return dp[-1]


def reverse_graph_acyclic(closure: tuple[bool, ...], target: int) -> tuple[bool, int]:
    n = len(closure)
    adjacency = [set() for _ in range(n)]
    indegree = [0] * n
    upper = 0
    for i in range(n):
        for j in range(i + 1, n):
            if closure[j - i]:
                adjacency[i].add(j)
            elif (j - i) % target == 0:
                adjacency[j].add(i)
                upper += 1
    for source in range(n):
        for target_vertex in adjacency[source]:
            indegree[target_vertex] += 1
    queue = [vertex for vertex, degree in enumerate(indegree) if degree == 0]
    visited = 0
    while queue:
        source = queue.pop()
        visited += 1
        for target_vertex in adjacency[source]:
            indegree[target_vertex] -= 1
            if indegree[target_vertex] == 0:
                queue.append(target_vertex)
    return visited == n, upper


def verify_poset_bellman(maximum_n: int) -> dict[str, int]:
    counts = {
        "prefixes": 0,
        "targets": 0,
        "permutations": 0,
        "displacement_extensions": 0,
        "displacement_bellman": 0,
    }
    for n in range(1, maximum_n + 1):
        permutations = tuple(itertools.permutations(range(n)))
        for gap_mask in range(1 << max(n - 1, 0)):
            gaps = tuple(gap + 1 for gap in range(n - 1) if gap_mask & (1 << gap))
            closure = additive_closure(gaps, n)
            counts["prefixes"] += 1

            holes = tuple(
                sum(not closure[difference] for difference in range(1, distance + 1))
                for distance in range(n)
            )
            brute_twice_v = 0
            for permutation in permutations:
                fixed = all(
                    permutation[i] < permutation[j]
                    for i in range(n)
                    for j in range(i + 1, n)
                    if closure[j - i]
                )
                if not fixed:
                    continue
                twice_v = sum(
                    (value - position) ** 2
                    for position, value in enumerate(permutation)
                )
                envelope = 0
                for position, value in enumerate(permutation):
                    assert position - holes[position] <= value
                    assert value <= position + holes[n - 1 - position]
                    envelope += max(
                        holes[position] ** 2,
                        holes[n - 1 - position] ** 2,
                    )
                assert twice_v <= envelope <= n * holes[-1] ** 2
                brute_twice_v = max(brute_twice_v, twice_v)
                counts["displacement_extensions"] += 1

            predecessors = []
            for v in range(n):
                mask = 0
                for u in range(v):
                    if closure[v - u]:
                        mask |= 1 << u
                predecessors.append(mask)
            minus_inf = -10**9
            displacement_dp = [minus_inf] * (1 << n)
            displacement_dp[0] = 0
            for mask in range(1 << n):
                if displacement_dp[mask] == minus_inf:
                    continue
                rank = mask.bit_count()
                for v in range(n):
                    if mask & (1 << v) or predecessors[v] & ~mask:
                        continue
                    new_mask = mask | (1 << v)
                    displacement_dp[new_mask] = max(
                        displacement_dp[new_mask],
                        displacement_dp[mask] + (rank - v) ** 2,
                    )
            assert displacement_dp[-1] == brute_twice_v
            counts["displacement_bellman"] += 1

            for target in range(1, n + 1):
                exact = poset_bellman_max(closure, target)
                brute = 0
                for permutation in permutations:
                    fixed = all(
                        permutation[i] < permutation[j]
                        for i in range(n)
                        for j in range(i + 1, n)
                        if closure[j - i]
                    )
                    if fixed:
                        brute = max(brute, chain_inversions(permutation, target))
                    counts["permutations"] += 1
                assert exact == brute
                acyclic, upper = reverse_graph_acyclic(closure, target)
                assert (exact == upper) == acyclic
                counts["targets"] += 1
    return counts


def displacement_potential(permutation: tuple[int, ...]) -> Fraction:
    return Fraction(
        sum((value - position) ** 2 for position, value in enumerate(permutation)),
        2,
    )


def rank_product_drop(permutation: tuple[int, ...], gap: int) -> int:
    total = 0
    for residue in range(gap):
        chain = permutation[residue::gap]
        for index, left in enumerate(chain):
            total += sum(
                gap * (left - right) for right in chain[index + 1 :] if left > right
            )
    return total


def small_rank_pair_capacity(n: int, bound: Fraction) -> int:
    maximum_distance = min(n - 1, bound.numerator // bound.denominator)
    return sum(n - distance for distance in range(1, maximum_distance + 1))


def verify_rank_product_stopping(maximum_n: int) -> dict[str, int]:
    counts = {"single_passes": 0, "lambda_checks": 0, "sharp_family": 0}
    for n in range(1, maximum_n + 1):
        for permutation in itertools.permutations(range(n)):
            for gap in range(1, n + 1):
                output = gap_sort(permutation, gap)
                moves = chain_inversions(permutation, gap)
                drop = displacement_potential(permutation) - displacement_potential(output)
                assert drop.denominator == 1
                assert drop == rank_product_drop(permutation, gap)
                if drop == 0:
                    assert moves == 0
                assert moves * moves * gap <= 4 * n * drop
                counts["single_passes"] += 1
                for twice_lambda in range(1, 2 * n * n + 1):
                    lam = Fraction(twice_lambda, 2)
                    capacity = small_rank_pair_capacity(n, lam / gap)
                    assert moves <= capacity + drop / lam
                    assert moves <= n * lam / gap + drop / lam
                    counts["lambda_checks"] += 1

    for m in range(1, maximum_n + 1):
        permutation = tuple(
            value
            for index in range(m)
            for value in (m + index, index)
        )
        assert gap_sort(permutation, 2) == permutation
        moves = chain_inversions(permutation, 1)
        drop = displacement_potential(permutation)
        assert moves == m * (m + 1) // 2
        assert drop == Fraction(m * (m + 1) * (2 * m + 1), 6)
        counts["sharp_family"] += 1
    return counts


def verify_direct_sums(maximum_n: int) -> dict[str, int]:
    counts = {"states": 0, "passes": 0}
    for n in range(2, maximum_n + 1):
        for split in range(1, n):
            for left in itertools.permutations(range(split)):
                for right in itertools.permutations(range(n - split)):
                    combined = direct_sum(left, right)
                    counts["states"] += 1
                    for gap in range(1, n + 1):
                        expected = direct_sum(gap_sort(left, gap), gap_sort(right, gap))
                        assert gap_sort(combined, gap) == expected
                        assert chain_inversions(combined, gap) == (
                            chain_inversions(left, gap) + chain_inversions(right, gap)
                        )
                        counts["passes"] += 1
    return counts


def insertion_comparators(n: int, gap: int) -> tuple[tuple[int, int], ...]:
    result = []
    for residue in range(gap):
        chain = list(range(residue, n, gap))
        for right in range(1, len(chain)):
            for left in range(right - 1, -1, -1):
                result.append((chain[left], chain[left + 1]))
    return tuple(result)


def all_swap_word(n: int, schedule: tuple[int, ...]) -> tuple[int, ...] | None:
    tokens = list(range(n))
    adjacency = [set() for _ in range(n)]
    indegree = [0] * n
    for gap in schedule:
        for left, right in insertion_comparators(n, gap):
            high_token, low_token = tokens[left], tokens[right]
            if high_token == low_token:
                raise AssertionError("token collision")
            if high_token not in adjacency[low_token]:
                adjacency[low_token].add(high_token)
                indegree[high_token] += 1
            tokens[left], tokens[right] = low_token, high_token
    queue = [token for token, degree in enumerate(indegree) if degree == 0]
    order = []
    while queue:
        token = queue.pop()
        order.append(token)
        for target in adjacency[token]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    if len(order) != n:
        return None
    rank = [0] * n
    for value, token in enumerate(order):
        rank[token] = value
    return tuple(rank)


def verify_token_dag(maximum_n: int) -> dict[str, int]:
    counts = {"two_matching_pairs": 0, "three_layer_family": 0}
    for n in range(3, maximum_n + 1):
        large = range(n // 2 + 1, n)
        for first in large:
            for second in range(n // 2 + 1, first):
                word = all_swap_word(n, (first, second))
                assert word is not None
                assert chain_inversions(word, first) == n - first
                state = gap_sort(word, first)
                assert chain_inversions(state, second) == n - second
                counts["two_matching_pairs"] += 1
    for m in range(5, maximum_n + 1):
        n = 2 * m + 1
        schedule = (2 * m, 2 * m - 1, m - 1)
        word = all_swap_word(n, schedule)
        assert word is not None
        state = word
        moves = []
        for gap in schedule:
            moves.append(chain_inversions(state, gap))
            state = gap_sort(state, gap)
        assert moves == [1, 2, m + 5]
        counts["three_layer_family"] += 1
    return counts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary-through", type=int, default=9)
    parser.add_argument("--permutation-through", type=int, default=8)
    parser.add_argument("--rank-coarea-through", type=int, default=7)
    parser.add_argument("--arbitrary-coarea-through", type=int, default=6)
    parser.add_argument("--poset-through", type=int, default=6)
    parser.add_argument("--rank-product-through", type=int, default=7)
    parser.add_argument("--direct-sum-through", type=int, default=7)
    parser.add_argument("--token-dag-through", type=int, default=10)
    args = parser.parse_args()
    binary = verify_binary(args.binary_through)
    permutations = verify_permutations(args.permutation_through)
    rank_coarea = verify_rank_coarea(args.rank_coarea_through)
    arbitrary = verify_arbitrary_rank_coarea(args.arbitrary_coarea_through)
    poset = verify_poset_bellman(args.poset_through)
    rank_product = verify_rank_product_stopping(args.rank_product_through)
    direct_sums = verify_direct_sums(args.direct_sum_through)
    token_dag = verify_token_dag(args.token_dag_through)
    print(
        {
            "binary": binary,
            "permutations": permutations,
            "rank_coarea": rank_coarea,
            "arbitrary_coarea": arbitrary,
            "poset_bellman": poset,
            "rank_product_stopping": rank_product,
            "direct_sums": direct_sums,
            "token_dag": token_dag,
        }
    )


if __name__ == "__main__":
    main()
