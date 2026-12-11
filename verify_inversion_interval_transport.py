"""Check token-inversion transport and rank-interval tail budgets (section 111)."""

from __future__ import annotations

import argparse
import itertools


def inversions(x: tuple[int, ...]) -> set[tuple[int, int]]:
    return {(a, b) for i, a in enumerate(x) for b in x[i + 1 :] if a > b}


def tail_count(pairs: set[tuple[int, int]], low: int, high: int) -> int:
    return sum(b <= low and a >= high for a, b in pairs)


def footrule(x: tuple[int, ...]) -> int:
    return sum(abs(value - position) for position, value in enumerate(x))


def verify_elementary(maximum_n: int) -> dict[str, int]:
    counts = {"states": 0, "inverted_swaps": 0, "tail_checks": 0}
    for n in range(1, maximum_n + 1):
        for x in itertools.permutations(range(n)):
            old = inversions(x)
            old_footrule = footrule(x)
            assert 2 * len(old) >= old_footrule
            counts["states"] += 1
            for i in range(n):
                for j in range(i + 1, n):
                    a, b = x[i], x[j]
                    if a < b:
                        continue
                    y = list(x)
                    y[i], y[j] = b, a
                    new = inversions(tuple(y))
                    deaths = {(a, b)}
                    births = set()
                    parents = {}
                    inside = 0
                    for c in x[i + 1 : j]:
                        if c < b:
                            deaths.add((a, c))
                            births.add((b, c))
                            parents[(b, c)] = (a, c)
                        elif c > a:
                            deaths.add((c, b))
                            births.add((c, a))
                            parents[(c, a)] = (c, b)
                        else:
                            deaths.update(((a, c), (c, b)))
                            inside += 1
                    assert old - new == deaths
                    assert new - old == births
                    assert len(set(parents.values())) == len(parents)
                    for (child_high, child_low), (parent_high, parent_low) in parents.items():
                        assert parent_low <= child_low < child_high <= parent_high
                        assert child_high - child_low < parent_high - parent_low
                    assert len(old) - len(new) == 1 + 2 * inside
                    overlap = max(0, min(j, a) - max(i, b))
                    new_footrule = footrule(tuple(y))
                    assert old_footrule - new_footrule == 2 * overlap
                    assert (len(old) - old_footrule // 2) - (len(new) - new_footrule // 2) == 1 + 2 * inside - overlap
                    assert sum(a - b for a, b in old) - sum(a - b for a, b in new) == (j - i) * (a - b)
                    for low in range(n - 1):
                        for high in range(low + 1, n):
                            delta = tail_count(old, low, high) - tail_count(new, low, high)
                            assert delta >= int(b <= low and a >= high)
                            counts["tail_checks"] += 1
                    counts["inverted_swaps"] += 1
    return counts


def adjacent_chain_pass(x: tuple[int, ...], gap: int):
    y = list(x)
    events = []
    for residue in range(gap):
        for end in range(residue + gap, len(y), gap):
            pos = end
            while pos >= residue + gap and y[pos - gap] > y[pos]:
                left = pos - gap
                events.append((y[left], y[pos], left, pos))
                y[left], y[pos] = y[pos], y[left]
                pos -= gap
    return tuple(y), events


def verify_rebirth(maximum_m: int) -> dict[str, int]:
    counts = {"families": 0, "passes": 0, "tracked_repetitions": 0}
    for m in range(1, maximum_m + 1):
        n = 2 * m
        x = tuple(range(m, n)) + tuple(range(m))
        tracked = []
        pair_gaps = {k: [] for k in range(1, n)}
        total = 0
        energy = 0
        for gap in range(n - 1, 0, -1):
            if gap >= m:
                r = n - 1 - gap
                expected = tuple(
                    m - r + 2 * i if i <= r else
                    m + i if i < m else
                    i - m if i < gap else
                    m - r - 1 + 2 * (i - gap)
                    for i in range(n)
                )
            else:
                p = m - gap
                expected = tuple(
                    i if i < p or i >= m + gap else
                    p + 1 + 2 * (i - p) if i < m else
                    p + 2 * (i - m)
                    for i in range(n)
                )
            assert x == expected
            x, events = adjacent_chain_pass(x, gap)
            assert len(events) == min(gap, n - gap)
            total += len(events)
            expected_events = {
                (2 * i + gap - m + 1, 2 * i + gap - m, i, i + gap)
                for i in range(max(0, m - gap), min(m - 1, n - gap - 1) + 1)
            }
            assert set(events) == expected_events
            for a, b, left, right in events:
                assert a == b + 1
                pair_gaps[a].append(gap)
                energy += gap * (a - b)
                if (a, b) == (m, m - 1):
                    tracked.append(gap)
                    assert (left, right) == ((n - 1 - gap) // 2, (n - 1 + gap) // 2)
            counts["passes"] += 1
        assert x == tuple(range(n))
        assert total == m * m
        assert energy == m ** 3
        assert tracked == list(range(n - 1, 0, -2))
        for k, active in pair_gaps.items():
            distance = abs(m - k)
            assert active == list(range(n - 1 - distance, distance, -2))
            assert len(active) == min(k, n - k)
            assert sum(active) == m * min(k, n - k)
        counts["families"] += 1
        counts["tracked_repetitions"] += len(tracked)
    return counts


def transitive_closure(rows: tuple[int, ...]) -> tuple[int, ...]:
    result = list(rows)
    for middle in range(len(rows)):
        for source in range(len(rows)):
            if result[source] & (1 << middle):
                result[source] |= result[middle]
    return tuple(result)


def known_correct_potential(x: tuple[int, ...], rows: tuple[int, ...]) -> int:
    positions = [0] * len(x)
    for position, rank in enumerate(x):
        positions[rank] = position
    correct = sum(
        bool(rows[a] & (1 << b)) and positions[a] < positions[b]
        for a in range(len(x))
        for b in range(a + 1, len(x))
    )
    return len(x) * (len(x) - 1) // 2 - correct


def verify_known_correct(maximum_n: int) -> dict[str, int]:
    counts = {"posets": 0, "states": 0, "comparisons": 0}
    for n in range(1, maximum_n + 1):
        arcs = tuple(itertools.combinations(range(n), 2))
        closures = set()
        for mask in range(1 << len(arcs)):
            rows = [0] * n
            for index, (a, b) in enumerate(arcs):
                if mask & (1 << index):
                    rows[a] |= 1 << b
            closures.add(transitive_closure(tuple(rows)))
        counts["posets"] += len(closures)
        for x in itertools.permutations(range(n)):
            for rows in closures:
                old = known_correct_potential(x, rows)
                counts["states"] += 1
                for i, j in arcs:
                    a, b = x[i], x[j]
                    extended = list(rows)
                    extended[min(a, b)] |= 1 << max(a, b)
                    extended = transitive_closure(tuple(extended))
                    y = list(x)
                    if a > b:
                        y[i], y[j] = b, a
                    new = known_correct_potential(tuple(y), extended)
                    assert old - new >= int(a > b), (x, rows, i, j)
                    counts["comparisons"] += 1
    return counts


def history_pass(x: tuple[int, ...], rows: tuple[int, ...], gap: int):
    y = list(x)
    learned = list(rows)
    for end in range(gap, len(y)):
        pos = end
        while pos >= gap:
            a, b = y[pos - gap], y[pos]
            learned[min(a, b)] |= 1 << max(a, b)
            if a < b:
                break
            y[pos - gap], y[pos] = b, a
            pos -= gap
    return tuple(y), transitive_closure(tuple(learned))


def verify_history_envelope(maximum_n: int) -> dict[str, int]:
    counts = {"prefixes": 0, "inputs": 0, "forced_arcs": 0}
    for n in range(1, maximum_n + 1):
        for mask in range(1 << (n - 1)):
            schedule = tuple(h for h in range(n - 1, 0, -1) if mask & (1 << (h - 1)))
            additive = [False] * n
            additive[0] = True
            for difference in range(1, n):
                additive[difference] = any(
                    difference >= h and additive[difference - h] for h in schedule
                )
            bound = sum(n - difference for difference in range(1, n) if not additive[difference])
            maximum = -1
            for input_word in itertools.permutations(range(n)):
                x, rows = input_word, (0,) * n
                for gap in schedule:
                    x, rows = history_pass(x, rows, gap)
                actual = known_correct_potential(x, rows)
                assert actual <= bound
                if input_word == tuple(range(n)):
                    assert actual == bound
                maximum = max(maximum, actual)
                for i in range(n):
                    for j in range(i + 1, n):
                        if additive[j - i]:
                            assert rows[x[i]] & (1 << x[j])
                            counts["forced_arcs"] += 1
                counts["inputs"] += 1
            assert maximum == bound
            counts["prefixes"] += 1
    return counts


def verify_weighted_hole_bounds(maximum_n: int) -> dict[str, int]:
    counts = {"gap_sets": 0, "nonempty_hole_sets": 0, "extremizers": 0}
    for n in range(1, maximum_n + 1):
        for mask in range(1 << (n - 1)):
            gaps = tuple(h for h in range(1, n) if mask & (1 << (h - 1)))
            closure = [False] * n
            closure[0] = True
            for d in range(1, n):
                closure[d] = any(d >= h and closure[d - h] for h in gaps)
            holes = [d for d in range(1, n) if not closure[d]]
            g = len(holes)
            weighted = sum(n - d for d in holes)
            assert 2 * weighted >= n * g
            assert weighted >= n * g - g * g
            assert weighted <= n * g - g * (g + 1) // 2
            if holes:
                f = holes[-1]
                assert f <= 2 * g - 1
                assert 4 * weighted >= n * (f + 1)
                assert weighted <= n * f - f * (f + 1) // 2
                counts["nonempty_hole_sets"] += 1
            counts["gap_sets"] += 1
        for g in range(n):
            ordinary = list(range(1, g + 1))
            assert sum(n - d for d in ordinary) == n * g - g * (g + 1) // 2
            if n >= 2 * g:
                odd = list(range(1, 2 * g, 2))
                assert sum(n - d for d in odd) == n * g - g * g
            counts["extremizers"] += 1
    return counts


def verify_digit_moments(maximum_t: int) -> dict[str, int]:
    counts = {"bases": 0, "residue_classes": 0, "holes": 0}
    for t in range(1, maximum_t + 1):
        m = 1 << t
        gaps = [m] + [m + (1 << j) for j in range(t)]
        limit = (t + 2) * m
        closure = [False] * limit
        closure[0] = True
        for d in range(1, limit):
            closure[d] = any(d >= h and closure[d - h] for h in gaps)
        for residue in range(m):
            apery = next(d for d in range(residue, limit, m) if closure[d])
            assert apery == residue.bit_count() * m + residue
            counts["residue_classes"] += 1
        holes = [d for d in range(1, limit) if not closure[d]]
        assert len(holes) == t * m // 2
        assert holes[-1] == t * m - 1
        assert 8 * sum(holes) == m * m * (t * t + t + 2) - 2 * m * (t + 1)
        counts["holes"] += len(holes)
        counts["bases"] += 1
    return counts


def verify_additive_pair_criterion(maximum_n: int) -> dict[str, int]:
    counts = {"weight_tables": 0, "inverted_swaps": 0}
    for n in range(2, maximum_n + 1):
        pairs = tuple((a, b) for a in range(n) for b in range(a))
        permutations = tuple(itertools.permutations(range(n)))
        for values in itertools.product((1, 2, 3), repeat=len(pairs)):
            weights = dict(zip(pairs, values))
            criterion = all(
                weights[a, b]
                - sum(max(0, weights[b, c] - weights[a, c]) for c in range(b))
                - sum(max(0, weights[c, a] - weights[c, b]) for c in range(a + 1, n))
                >= 1
                for a, b in pairs
            )
            actual = True
            for x in permutations:
                old = sum(weights[pair] for pair in inversions(x))
                for i in range(n):
                    for j in range(i + 1, n):
                        if x[i] < x[j]:
                            continue
                        y = list(x)
                        y[i], y[j] = y[j], y[i]
                        drop = old - sum(weights[pair] for pair in inversions(tuple(y)))
                        actual &= drop >= 1
                        counts["inverted_swaps"] += 1
            assert criterion == actual
            counts["weight_tables"] += 1
    return counts


def compatible_inversion_maximum(x: tuple[int, ...], rows: tuple[int, ...]) -> int:
    n = len(x)
    positions = {token: index for index, token in enumerate(x)}
    predecessors = [sum(1 << u for u in range(n) if rows[u] & (1 << v)) for v in range(n)]
    values = [-1] * (1 << n)
    values[0] = 0
    for mask, value in enumerate(values):
        if value < 0:
            continue
        for v in range(n):
            if mask & (1 << v) or predecessors[v] & ~mask:
                continue
            gain = sum(
                positions[u] < positions[v] and not (mask & (1 << u)) for u in range(n)
            )
            target = mask | (1 << v)
            values[target] = max(values[target], value + gain)
    assert values[-1] >= 0
    return values[-1]


def verify_compatible_potential(maximum_n: int) -> dict[str, int]:
    counts = {"states": 0, "extensions": 0, "comparisons": 0}
    for n in range(1, maximum_n + 1):
        arcs = tuple(itertools.combinations(range(n), 2))
        closures = set()
        words = tuple(itertools.permutations(range(n)))
        for mask in range(1 << len(arcs)):
            rows = [0] * n
            for index, (a, b) in enumerate(arcs):
                if mask & (1 << index):
                    rows[a] |= 1 << b
            closures.add(transitive_closure(tuple(rows)))
        for rows in closures:
            extensions = []
            for order in words:
                positions = {token: index for index, token in enumerate(order)}
                if all(not (rows[a] & (1 << b)) or positions[a] < positions[b] for a, b in arcs):
                    extensions.append(positions)
                    counts["extensions"] += 1
            for x in words:
                old = compatible_inversion_maximum(x, rows)
                direct = max(
                    sum(positions[a] > positions[b] for i, a in enumerate(x) for b in x[i + 1 :])
                    for positions in extensions
                )
                assert old == direct
                assert old <= known_correct_potential(x, rows)
                for i, j in arcs:
                    a, b = x[i], x[j]
                    extended = list(rows)
                    extended[min(a, b)] |= 1 << max(a, b)
                    extended = transitive_closure(tuple(extended))
                    y = list(x)
                    if a > b:
                        y[i], y[j] = b, a
                    assert compatible_inversion_maximum(tuple(y), extended) <= old - int(a > b)
                    counts["comparisons"] += 1
                counts["states"] += 1
    return counts


def verify_entropy_stalls(maximum_m: int) -> dict[str, int]:
    counts = {"families": 0, "moves": 0, "stalls": 0}
    for m in range(1, maximum_m + 1):
        x = tuple(v for i in range(m) for v in (2 * m + i, m + i, i))
        output, events = adjacent_chain_pass(x, 3)
        assert output == x and not events
        expected_moves = 3 * m * (m + 1) // 2
        assert len(inversions(x)) == expected_moves
        initial_footrule = footrule(x)
        assert initial_footrule == 2 * m * (m + 1) + m * m // 2
        y = list(x)
        moves = stalls = 0
        for end in range(1, len(y)):
            pos = end
            while pos and y[pos - 1] > y[pos]:
                a, b = y[pos - 1], y[pos]
                drop = abs(a - (pos - 1)) + abs(b - pos) - abs(b - (pos - 1)) - abs(a - pos)
                assert drop in (0, 2)
                stalls += drop == 0
                moves += 1
                y[pos - 1], y[pos] = b, a
                pos -= 1
        assert y == list(range(3 * m))
        assert moves == expected_moves
        assert stalls == (m + 1) ** 2 // 4
        counts["families"] += 1
        counts["moves"] += moves
        counts["stalls"] += stalls
    x = (2, 4, 0, 5, 1, 3)
    y, events = adjacent_chain_pass(x, 3)
    assert y == (2, 1, 0, 5, 4, 3) and len(events) == 1
    assert (len(inversions(x)), footrule(x)) == (7, 14)
    assert (len(inversions(y)), footrule(y)) == (6, 8)
    return counts


def verify_rank_interval_and_fractional(maximum_n: int) -> dict[str, int]:
    counts = {"posets": 0, "exact_intervals": 0, "core_reversals": 0, "fractional_thresholds": 0}
    for n in range(1, maximum_n + 1):
        arcs = tuple(itertools.combinations(range(n), 2))
        closures = set()
        words = tuple(itertools.permutations(range(n)))
        for mask in range(1 << len(arcs)):
            rows = [0] * n
            for index, (a, b) in enumerate(arcs):
                if mask & (1 << index):
                    rows[a] |= 1 << b
            closures.add(transitive_closure(tuple(rows)))
        for rows in closures:
            lower = [sum(bool(rows[u] & (1 << v)) for u in range(n)) for v in range(n)]
            successor_counts = [row.bit_count() for row in rows]
            upper = [n - 1 - count for count in successor_counts]
            observed = [set() for _ in range(n)]
            for word in words:
                positions = {token: index for index, token in enumerate(word)}
                if all(not (rows[a] & (1 << b)) or positions[a] < positions[b] for a, b in arcs):
                    for token, position in positions.items():
                        observed[token].add(position)
            for v in range(n):
                assert observed[v] == set(range(lower[v], upper[v] + 1))
                counts["exact_intervals"] += 1
            t = max(lower + successor_counts)
            if 2 * t < n:
                ranks = tuple(i if i < t or i >= n - t else n - 1 - i for i in range(n))
                assert sorted(ranks) == list(range(n))
                assert all(lower[v] <= ranks[v] <= upper[v] for v in range(n))
                assert footrule(ranks) == (n - 2 * t) ** 2 // 2
                counts["core_reversals"] += 1
            numerator_sum = 0
            for s in range(1, n):
                # Constant z=s/n satisfies every ideal edge and exact total mass s.
                numerator_sum += 2 * s * (n - s)
                counts["fractional_thresholds"] += 1
            assert 3 * numerator_sum == n * (n * n - 1)
            counts["posets"] += 1
    return counts


def verify_height_moment_embedding(maximum_n: int) -> dict[str, int]:
    counts = {"gap_sets": 0, "ideals": 0, "embeddings": 0, "edge_constraints": 0}
    for n in range(1, maximum_n + 1):
        for mask in range(1 << (n - 1)):
            gaps = tuple(h for h in range(1, n) if mask & (1 << (h - 1)))
            closure = [False] * (n + 1)
            closure[0] = True
            for d in range(1, n + 1):
                closure[d] = any(d >= h and closure[d - h] for h in gaps)
            predecessors = [sum(1 << i for i in range(j) if closure[j - i]) for j in range(n)]
            for ideal in range(1 << n):
                if any(ideal & (1 << v) and predecessors[v] & ~ideal for v in range(n)):
                    continue
                cardinality = ideal.bit_count()
                counts["ideals"] += 1
                for q in range(1, n + 1):
                    if not closure[q]:
                        continue
                    heights = [sum(bool(ideal & (1 << i)) for i in range(r, n, q)) for r in range(q)]
                    initial = [sum(i < cardinality for i in range(r, n, q)) for r in range(q)]
                    hamming = sum(bool(ideal & (1 << i)) != (i < cardinality) for i in range(n))
                    assert sum(abs(a - b) for a, b in zip(heights, initial)) == hamming
                    assert sum(heights) == cardinality
                    # Rank-one moment embedding: total second moment fixes cardinality exactly.
                    assert sum(a * b for a in heights for b in heights) == cardinality ** 2
                    centered_scaled = [q * a - cardinality for a in heights]
                    assert sum(centered_scaled) == 0
                    rounding_scaled = sum(abs(q * a - cardinality) for a in initial)
                    assert max(0, q * hamming - rounding_scaled) ** 2 <= q * sum(a * a for a in centered_scaled)
                    for gap in range(1, q):
                        if not closure[gap] or not closure[q - gap]:
                            continue
                        for residue in range(q):
                            target = (residue + gap) % q
                            delta = (residue + gap) // q
                            assert heights[target] <= heights[residue] + delta
                            assert heights[residue] <= heights[target] + 1 - delta
                            assert (heights[target] - heights[residue]) ** 2 <= 1
                            counts["edge_constraints"] += 1
                    counts["embeddings"] += 1
            counts["gap_sets"] += 1
    return counts


def verify_pass_height_link(maximum_n: int) -> dict[str, int]:
    counts = {"passes": 0, "threshold_states": 0, "height_coordinates": 0, "moment_entries": 0}
    for n in range(2, maximum_n + 1):
        for x in itertools.permutations(range(n)):
            for gap in range(1, n):
                y, events = adjacent_chain_pass(x, gap)
                chains = [list(range(r, n, gap)) for r in range(gap)]
                sigma = [sorted(x[i] for i in chain) for chain in chains]
                assert sum(
                    sum(x[a] > x[b] for index, a in enumerate(chain) for b in chain[index + 1 :])
                    for chain in chains
                ) == len(events)
                for s in range(1, n):
                    cut = [sum(v < s for v in order) for order in sigma]
                    assert sum(cut) == s
                    for residue, chain in enumerate(chains):
                        assert {x[i] for i in chain if x[i] < s} == set(sigma[residue][:cut[residue]])
                        assert [y[i] < s for i in chain] == [j < cut[residue] for j in range(len(chain))]
                    for q in range(gap, n + 1, gap):
                        # A[r,C] is the post-q height contribution of one h-chain local cut.
                        contributions = [
                            [sum(i % q == r and local < cut[c] for local, i in enumerate(chain)) for c, chain in enumerate(chains)]
                            for r in range(q)
                        ]
                        heights = [sum(y[i] < s for i in range(r, n, q)) for r in range(q)]
                        assert [sum(row) for row in contributions] == heights
                        for r in range(q):
                            for u in range(q):
                                linked = sum(contributions[r][c] * contributions[u][e] for c in range(gap) for e in range(gap))
                                assert linked == heights[r] * heights[u]
                                counts["moment_entries"] += 1
                        assert sum(a * b for a in heights for b in heights) == s * s
                        counts["height_coordinates"] += q
                        counts["threshold_states"] += 1
                assert len(inversions(y)) <= 2 * footrule(y)
                counts["passes"] += 1
    return counts


def verify_atomic_height_strict_gain() -> dict[str, int]:
    def tokens(swap_c: int, swap_e: int):
        return ([2, 0] if swap_c else [0, 2], [3, 1] if swap_e else [1, 3])

    counts = {"cardinal_joint_entries": 0, "feasible_entries": 0, "real_assignments": 0}
    maxima = []
    for threshold in (1, 2, 3):
        initial = ((threshold + 1) // 2, threshold // 2)
        maximum = 0
        for s, u, k_c, k_e in itertools.product(range(2), range(2), range(3), range(3)):
            if k_c + k_e != threshold:
                continue
            counts["cardinal_joint_entries"] += 1
            c, e = tokens(s, u)
            low = set(c[:k_c] + e[:k_e])
            if 3 in low and 0 not in low:
                continue
            counts["feasible_entries"] += 1
            hamming = abs(k_c - initial[0]) + abs(k_e - initial[1])
            bound = 2 * (1 - u) if threshold == 1 else 2 * (1 - s) if threshold == 3 else 2
            assert hamming <= bound
            maximum = max(maximum, hamming)
        maxima.append(maximum)
    assert maxima == [2, 2, 2]
    # Feasible joint relaxation optimum 12: shared sigma=(no swap,no swap), nonnested cuts.
    low_sets = ({1}, {0, 2}, {0, 1, 3})
    for threshold, low in enumerate(low_sets, 1):
        assert len(low) == threshold
        assert not (2 in low and 0 not in low)
        assert not (3 in low and (0 not in low or 1 not in low))
        assert len(low.symmetric_difference(set(range(threshold)))) == 2
    assert 2 * sum(maxima) == 12
    real_joint_maximum = 0
    max_reward = max_post_footrule = 0
    for x in itertools.permutations(range(4)):
        if x[0] > x[3]:
            continue
        y, events = adjacent_chain_pass(x, 2)
        real_joint_maximum = max(real_joint_maximum, len(events) + 2 * footrule(y))
        max_reward = max(max_reward, len(events))
        max_post_footrule = max(max_post_footrule, footrule(y))
        counts["real_assignments"] += 1
    assert real_joint_maximum == 8
    assert max_reward + 2 * max_post_footrule == 10
    assert max_reward + 2 * sum(maxima) == 14
    return counts


def verify_expected_nesting_certificate() -> dict[str, int]:
    from fractions import Fraction

    counts = {"entry_inequalities": 0, "weighted_directions": 0, "actual_assignments": 0, "moment_artifacts": 0}
    for threshold in (1, 2, 3):
        for s, u, k, ell in itertools.product(range(2), range(2), range(3), range(3)):
            if k + ell != threshold:
                continue
            c = [2, 0] if s else [0, 2]
            e = [3, 1] if u else [1, 3]
            low = set(c[:k] + e[:ell])
            physical = set([0, 2][:k] + [1, 3][:ell])
            if (3 in low and 0 not in low) or (3 in physical and 0 not in physical):
                continue
            hamming = len(physical.symmetric_difference(set(range(threshold))))
            if threshold == 1:
                assert hamming + u <= 1 + (1 in low)
            elif threshold == 2:
                assert hamming <= 1 - (1 in low) + (2 in low)
            else:
                assert hamming + s + (2 in low) <= 2
            counts["entry_inequalities"] += 1
    assert counts["entry_inequalities"] == 19
    actual = []
    for x in itertools.permutations(range(4)):
        if x[0] > x[3]:
            continue
        y, events = adjacent_chain_pass(x, 2)
        reward, terminal = len(events), footrule(y)
        assert reward + terminal <= 4
        actual.append((reward, terminal))
        counts["actual_assignments"] += 1
    for witness, expected in (((1, 0, 3, 2), (0, 4)), ((1, 3, 0, 2), (2, 2))):
        y, events = adjacent_chain_pass(witness, 2)
        assert (len(events), footrule(y)) == expected
    directions = [Fraction(0), Fraction(1, 3), Fraction(1), Fraction(3, 2), Fraction(3)]
    for alpha, beta in itertools.product(directions, repeat=2):
        expected = max(4 * beta, 2 * alpha + 2 * beta)
        assert max(alpha * r + beta * f for r, f in actual) == expected
        counts["weighted_directions"] += 1
    # D6: a true common nested mixture, with an alternative height law
    # retaining all first/second moments but inflating unary Hamming.
    orders = ((1, 3, 5, 0, 2, 4), tuple(range(6)))
    true_heights = []
    for order in orders:
        ranks = [order.index(v) for v in range(6)]
        assert ranks[0] < ranks[4] and ranks[1] < ranks[5]
        assert ranks[0] < ranks[2] < ranks[4] and ranks[1] < ranks[3] < ranks[5]
        true_heights.append(tuple(sum(v % 2 == r for v in order[:3]) for r in range(2)))
    assert true_heights == [(0, 3), (2, 1)]
    laws = ((Fraction(1, 3), Fraction(1, 2), Fraction(0), Fraction(1, 6)),
            (Fraction(1, 6), Fraction(0), Fraction(1, 2), Fraction(1, 3)))
    for r, (law, initial) in enumerate(zip(laws, (2, 1))):
        assert sum(law) == 1
        for power in (1, 2):
            assert sum(p * j ** power for j, p in enumerate(law)) == sum(Fraction(h[r] ** power, 2) for h in true_heights)
        assert sum(p * abs(j - initial) for j, p in enumerate(law)) == Fraction(4, 3)
    assert sum(Fraction(h[0] * h[1], 2) for h in true_heights) == 1
    assert sum(Fraction(abs(h[0] - 2) + abs(h[1] - 1), 2) for h in true_heights) == 2
    counts["moment_artifacts"] += 1
    return counts


def verify_full_height_histogram(maximum_n: int = 8) -> dict[str, int]:
    from fractions import Fraction

    counts = {"prefix_histograms": 0, "five_token_rows": 0, "actual_assignments": 0, "post_allocations": 0}
    for n in range(1, maximum_n + 1):
        for q in range(1, n + 1):
            for mask in range(1 << n):
                theta = [int(bool(mask & (1 << i))) for i in range(n)]
                if any(theta[i] < theta[i + q] for i in range(n - q)):
                    continue
                threshold = sum(theta)
                histogram_hamming = 0
                for r in range(q):
                    occupancy = theta[r:n:q]
                    law = [1 - occupancy[0]] + [a - b for a, b in zip(occupancy, occupancy[1:])] + [occupancy[-1]]
                    assert sum(law) == 1 and min(law) >= 0
                    assert sum(j * p for j, p in enumerate(law)) == sum(occupancy)
                    assert sum(j * j * p for j, p in enumerate(law)) == sum((2 * j + 1) * value for j, value in enumerate(occupancy))
                    initial = sum(i < threshold for i in range(r, n, q))
                    histogram_hamming += sum(p * abs(j - initial) for j, p in enumerate(law))
                assert histogram_hamming == sum(value != (i < threshold) for i, value in enumerate(theta))
                counts["prefix_histograms"] += 1
    c_orders, e_orders = ((0, 4, 2), (2, 0, 4)), ((1, 3), (3, 1))
    rows = {
        1: ((0, 1, 0, 1), (1, 0, 0, 1)),
        2: ((0, 1, 0, 2), (1, 0, 2, 0)),
        3: ((0, 1, 1, 2), (1, 0, 3, 0)),
        4: ((0, 0, 3, 1), (1, 1, 3, 1)),
    }
    previous = [Fraction(0)] * 5
    total_hamming = 0
    for t, cut_rows in rows.items():
        assert sorted(row[0] for row in cut_rows) == [0, 1]
        assert sorted(row[1] for row in cut_rows) == [0, 1]
        memberships = [Fraction(0)] * 5
        height_laws = [[Fraction(0)] * 4, [Fraction(0)] * 3]
        occupancies = [Fraction(0)] * 5
        second = [[Fraction(0)] * 2 for _ in range(2)]
        for c, e, k, ell in cut_rows:
            low = set(c_orders[c][:k] + e_orders[e][:ell])
            physical = set((0, 2, 4)[:k] + (1, 3)[:ell])
            assert len(low) == len(physical) == t
            assert not (4 in low and 0 not in low)
            assert len(physical.symmetric_difference(set(range(t)))) == 2
            heights = (k, ell)
            for v in low:
                memberships[v] += Fraction(1, 2)
            for v in physical:
                occupancies[v] += Fraction(1, 2)
            for r in range(2):
                height_laws[r][heights[r]] += Fraction(1, 2)
                for u in range(2):
                    second[r][u] += Fraction(heights[r] * heights[u], 2)
            counts["five_token_rows"] += 1
        assert all(a <= b for a, b in zip(previous, memberships))
        previous = memberships
        assert sum(sum(row) for row in second) == t * t
        for r in range(2):
            theta = occupancies[r:5:2]
            derived = [1 - theta[0]] + [a - b for a, b in zip(theta, theta[1:])] + [theta[-1]]
            assert derived == height_laws[r]
            assert second[r][r] == sum((2 * j + 1) * value for j, value in enumerate(theta))
        total_hamming += sum(abs(int(i < t) - value) for i, value in enumerate(occupancies))
    assert total_hamming == 8
    assert Fraction(3, 2) + 2 * total_hamming == Fraction(35, 2)
    true_joint = 0
    for x in itertools.permutations(range(5)):
        if x[0] > x[4]:
            continue
        y, events = adjacent_chain_pass(x, 2)
        assert len(events) <= 2 and footrule(y) <= 6
        true_joint = max(true_joint, len(events) + 2 * footrule(y))
        counts["actual_assignments"] += 1
    assert true_joint == 14 and counts["actual_assignments"] == 60
    for c_ranks in itertools.combinations(range(5), 3):
        e_ranks = sorted(set(range(5)) - set(c_ranks))
        post = (c_ranks[0], e_ranks[0], c_ranks[1], e_ranks[1], c_ranks[2])
        assert footrule(post) <= 6
        counts["post_allocations"] += 1
    y, events = adjacent_chain_pass((0, 4, 2, 3, 1), 2)
    assert len(events) == 2 and footrule(y) == 6
    return counts


def verify_combined_threshold_nesting() -> dict[str, int]:
    import json
    from collections import defaultdict
    from fractions import Fraction
    from pathlib import Path

    data = json.loads(Path(__file__).with_name("scratch-agent-combined-nesting-gap-D10-61.json").read_text(encoding="utf-8"))
    assert data["D"] == 10 and data["h"] == 3 and data["prefix"] == [8, 7, 6]
    n, h, chains = data["D"], data["h"], data["chains"]
    prefix_arcs = {(i, i + gap) for gap in data["prefix"] for i in range(n - gap)}
    threshold_laws = defaultdict(list)
    for row in data["rows"]:
        threshold_laws[row["t"]].append((row, Fraction(row["numerator"], row["denominator"])))
    previous_tokens = previous_physical = [Fraction(0)] * n
    shared_orders = None
    total_hamming = Fraction(0)
    counts = {"rational_rows": 0, "actual_row_embeddings": 0, "compatible_assignments": 0}
    for t in range(1, n):
        assert sum(p for _, p in threshold_laws[t]) == 1
        orders = [defaultdict(Fraction) for _ in chains]
        tokens, physical = [Fraction(0)] * n, [Fraction(0)] * n
        for row, p in threshold_laws[t]:
            low, post_low = set(row["low"]), set(row["physical"])
            assert len(low) == len(post_low) == t
            assert [len(post_low.intersection(c)) for c in chains] == row["cuts"]
            arcs = set(prefix_arcs)
            local_reward = 0
            for c, choice in enumerate(row["orders"]):
                seq = data["local_orders"][c][choice]["tokens"]
                assert sorted(seq) == sorted(chains[c])
                arcs.update((a, b) for j, a in enumerate(seq) for b in seq[j + 1:])
                orders[c][choice] += p
                local_reward += data["local_orders"][c][choice]["reward"]
            # Construct a full rank order at this threshold, selecting all low
            # tokens first. This checks genuine per-threshold actual embedding,
            # including every cycle constraint, instead of only testing moments.
            remaining, selected = set(range(n)), []
            while remaining:
                phase = low & remaining if low & remaining else remaining
                available = [v for v in phase if not any(b == v and a in remaining for a, b in arcs)]
                assert available, (t, row)
                v = min(available)
                selected.append(v)
                remaining.remove(v)
            rank_word = tuple(selected.index(v) for v in range(n))
            state = rank_word
            for gap in data["prefix"]:
                state, events = adjacent_chain_pass(state, gap)
                assert not events and state == rank_word
            post, events = adjacent_chain_pass(rank_word, h)
            assert len(events) == local_reward
            assert {i for i, rank in enumerate(post) if rank < t} == post_low
            hamming = len(post_low.symmetric_difference(set(range(t))))
            assert hamming == row["hamming"]
            total_hamming += p * hamming
            for v in low:
                tokens[v] += p
            for v in post_low:
                physical[v] += p
            counts["rational_rows"] += 1
            counts["actual_row_embeddings"] += 1
        assert all(a <= b for a, b in zip(previous_tokens, tokens))
        assert all(a <= b for a, b in zip(previous_physical, physical))
        previous_tokens, previous_physical = tokens, physical
        if shared_orders is None:
            shared_orders = orders
        else:
            assert shared_orders == orders
    reward = sum(p * data["local_orders"][c][o]["reward"] for c, law in enumerate(shared_orders) for o, p in law.items())
    assert reward == Fraction(16, 5) and total_hamming == Fraction(122, 5)
    assert reward + 2 * total_hamming == 52
    true_maximum = 0
    actual_tradeoff = {}
    # Independent enumeration through rank permutations, rather than the
    # witness author's recursive linear-extension enumeration.
    for x in itertools.permutations(range(n)):
        if any(x[a] > x[b] for a, b in prefix_arcs):
            continue
        post, events = adjacent_chain_pass(x, h)
        terminal = footrule(post)
        assert terminal <= 24 and len(events) + terminal <= 27
        actual_tradeoff[len(events)] = max(actual_tradeoff.get(len(events), 0), terminal)
        true_maximum = max(true_maximum, len(events) + 2 * footrule(post))
        counts["compatible_assignments"] += 1
    assert true_maximum == 51 and counts["compatible_assignments"] == 106290
    assert actual_tradeoff == {0: 24, 1: 24, 2: 24, 3: 24, 4: 22, 5: 22}
    return counts


def verify_sparse_threshold_transport() -> dict[str, int]:
    from fractions import Fraction

    counts = {"scalar_law_pairs": 0, "two_token_law_pairs": 0, "hall_counterexample_thresholds": 0}
    scalar_laws = [p for p in itertools.product(range(6), repeat=3) if sum(p) == 5]
    for p, q in itertools.product(scalar_laws, repeat=2):
        tails = all(sum(p[a:]) <= sum(q[a:]) <= sum(p[max(0, a - 1):]) for a in range(1, 4))
        xp = [v for v, count in enumerate(p) for _ in range(count)]
        yq = [v for v, count in enumerate(q) for _ in range(count)]
        assert tails == all(x <= y <= x + 1 for x, y in zip(xp, yq))
        counts["scalar_law_pairs"] += 1
    binary_laws = [p for p in itertools.product(range(6), repeat=4) if sum(p) == 5]
    allowed = ({0, 1, 2}, {1, 3}, {2, 3}, {3})
    for p, q in itertools.product(binary_laws, repeat=2):
        five = (p[3] <= q[3] and q[0] <= p[0]
                and p[1] + p[3] <= q[1] + q[3]
                and p[2] + p[3] <= q[2] + q[3]
                and p[0] + q[3] <= 5)
        hall = True
        for mask in range(16):
            neighbors = set().union(*(allowed[i] for i in range(4) if mask & (1 << i)))
            if sum(p[i] for i in range(4) if mask & (1 << i)) > sum(q[j] for j in neighbors):
                hall = False
                break
        assert five == hall
        counts["two_token_law_pairs"] += 1
    # Even all singleton 0/1 speed constraints do not imply a common
    # four-chain height path; this is a structural example, not an objective gap.
    laws = {
        1: ({0}, {1}), 2: ({0, 1}, {2, 3}),
        3: ({0, 1, 2}, {0, 1, 3}),
        **{t: (set(range(t)), set(range(t))) for t in range(4, 9)},
    }
    previous = [[Fraction(1), Fraction(0), Fraction(0)] for _ in range(4)]
    for t, low_sets in laws.items():
        heights = [[sum(v % 4 == r for v in low) for r in range(4)] for low in low_sets]
        for low in low_sets:
            assert len(low) == t and not (7 in low and 0 not in low)
            assert all(not (i + 4 in low and i not in low) for i in range(4))
        current = [[sum(Fraction(1, 2) for h in heights if h[r] == j) for j in range(3)] for r in range(4)]
        for p, q in zip(previous, current):
            assert all(sum(p[a:]) <= sum(q[a:]) <= sum(p[max(0, a - 1):]) for a in range(1, 4))
        previous = current
        counts["hall_counterexample_thresholds"] += 1
    source = {(1, 0, 0, 0), (0, 1, 0, 0)}
    targets = {(1, 1, 0, 0): Fraction(1, 2), (0, 0, 1, 1): Fraction(1, 2)}
    reachable = {v for v in targets if any(all(b >= a for a, b in zip(u, v)) and sum(v) == sum(u) + 1 for u in source)}
    assert sum(targets[v] for v in reachable) == Fraction(1, 2) < 1
    return counts


def verify_history_frontier_state_bounds() -> dict[str, int]:
    import math

    counts = {"history_cases": 0, "ideals": 0, "extension_area_checks": 0}
    for n in range(1, 6):
        for mask in range(1 << (n - 1)):
            gaps = tuple(g for g in range(n - 1, 0, -1) if mask & (1 << (g - 1)))
            closure = {0}
            for value in range(1, n):
                if any(value - g in closure for g in gaps):
                    closure.add(value)
            genus = n - len(closure)
            for initial in itertools.permutations(range(n)):
                state, rows = initial, (0,) * n
                for gap in gaps:
                    state, rows = history_pass(state, rows, gap)
                positions = tuple(state.index(v) for v in range(n))
                preds = tuple(sum(1 << u for u in range(n) if rows[u] & (1 << v)) for v in range(n))
                lo = tuple(p.bit_count() for p in preds)
                hi = tuple(n - 1 - row.bit_count() for row in rows)
                f_star = 0
                for order in itertools.permutations(range(n)):
                    rank = tuple(order.index(v) for v in range(n))
                    if any(rank[u] > rank[v] for u in range(n) for v in range(n) if rows[u] & (1 << v)):
                        continue
                    f_star = max(f_star, sum(abs(positions[v] - rank[v]) for v in range(n)))
                cardinal = [0] * (n + 1)
                for ideal in range(1 << n):
                    if any(ideal & (1 << v) and preds[v] & ~ideal for v in range(n)):
                        continue
                    t = ideal.bit_count()
                    forced = sum(1 << v for v in range(n) if hi[v] < t)
                    frontier = sum(1 << v for v in range(n) if lo[v] < t <= hi[v])
                    assert forced & ~ideal == 0 and ideal & ~(forced | frontier) == 0
                    assert frontier.bit_count() <= 2 * genus
                    area = sum(positions[v] for v in range(n) if ideal & (1 << v)) - t * (t - 1) // 2
                    assert 0 <= 2 * area <= f_star
                    cardinal[t] += 1
                    counts["ideals"] += 1
                    counts["extension_area_checks"] += 1
                for t, number in enumerate(cardinal):
                    b = sum(lo[v] < t <= hi[v] for v in range(n))
                    required = t - sum(hi[v] < t for v in range(n))
                    assert number <= math.comb(b, required)
                assert sum(cardinal) <= (n + 1) * 4 ** genus
                counts["history_cases"] += 1
    return counts


def verify_common_birth_rank_green() -> dict[str, int]:
    counts = {"words": 0, "passes": 0, "green_pairs": 0, "strict_passes": 0, "queue_decompositions": 0}
    for n in range(2, 9):
        words = [tuple(g for g in range(n - 1, 0, -1) if mask & (1 << (g - 1))) for mask in range(1 << (n - 1))]
        if n <= 6:
            words += list(itertools.product(range(1, n), repeat=3))
        for word in words:
            closure = {0}
            before = []
            birth = [len(word) + 1] * n
            birth[0] = 0
            for step, gap in enumerate(word, 1):
                before.append(set(closure))
                for value in range(n):
                    if value - gap in closure:
                        closure.add(value)
                for value in closure:
                    if birth[value] == len(word) + 1:
                        birth[value] = step
            positions = sorted(range(n), key=lambda i: (birth[n - 1 - i], i))
            initial = tuple(positions.index(i) for i in range(n))
            state = initial
            total_green = 0
            for stage, (gap, semigroup) in enumerate(zip(word, before)):
                cutoff = len(semigroup)
                active_cutoff = sum(value <= stage + 1 for value in birth)
                assert all(state[i] == initial[i] for i in range(n) if initial[i] >= cutoff)
                mask = [int(n - 1 - i in semigroup) for i in range(n)]
                assert [int(v < cutoff) for v in state] == mask
                green = sum(1 for u in range(n) if u not in semigroup for v in range(u) if v in semigroup and (u - v) % gap == 0)
                binary, binary_events = adjacent_chain_pass(tuple(1 - b for b in mask), gap)
                state, events = adjacent_chain_pass(state, gap)
                assert len(binary_events) == green <= len(events)
                assert all(high < active_cutoff for high, low, _, _ in events)
                assert all(low < cutoff for high, low, _, _ in events)
                cross = sum(low < cutoff <= high for high, low, _, _ in events)
                old_internal = sum(high < cutoff for high, low, _, _ in events)
                assert cross == green and len(events) == green + old_internal
                counts["queue_decompositions"] += 1
                assert [int(v < cutoff) for v in state] == [1 - b for b in binary]
                counts["strict_passes"] += len(events) > green
                counts["passes"] += 1
                total_green += green
            assert total_green <= n * (n - 1) // 2
            counts["green_pairs"] += total_green
            counts["words"] += 1
    return counts


def verify_birth_green_packing_boundaries() -> dict[str, int]:
    counts = {"pratt_words": 0, "high_prefixes": 0, "width_one_masks": 0}
    for n in range(2, 129):
        gaps = set()
        power2 = 1
        while power2 < n:
            gap = power2
            while gap < n:
                gaps.add(gap)
                gap *= 3
            power2 *= 2
        closure = {0}
        total = 0
        for gap in sorted(gaps, reverse=True):
            old = set(closure)
            per_residue = [0] * gap
            green = 0
            for value in range(n):
                if value in old:
                    per_residue[value % gap] += 1
                else:
                    green += per_residue[value % gap]
            for value in range(gap, n):
                if value - gap in closure:
                    closure.add(value)
            assert green == len(closure - old)
            total += green
        assert total == n - 1
        counts["pratt_words"] += 1
    for n in range(4, 25):
        for length in range(1, n // 2):
            word = tuple(range(n - 1, n - length - 1, -1))
            closure = {0}
            for gap in word:
                green = sum(u not in closure and v in closure and (u - v) % gap == 0 for u in range(n) for v in range(u))
                assert green == 1
                closure.add(gap)
            middle = n - 2 * length
            a = middle // 2
            low = set(range(length)) | set(range(length + a, n - length))
            mask = tuple(int(i not in low) for i in range(n))
            for gap in word:
                post, events = adjacent_chain_pass(mask, gap)
                assert post == mask and not events
            post, events = adjacent_chain_pass(mask, 1)
            assert len(events) == middle * middle // 4
            counts["high_prefixes"] += 1
    for n in range(2, 10):
        for gap in range(1, n):
            for mask in itertools.product((0, 1), repeat=n):
                if any(mask[i] > mask[j] for i in range(n) for j in range(i + gap + 1, n)):
                    continue
                _, events = adjacent_chain_pass(mask, gap)
                assert len(events) <= 1
                counts["width_one_masks"] += 1
    return counts


def verify_round_robin_rank_potential() -> dict[str, int]:
    from functools import lru_cache

    counts = {"grids": 0, "states": 0, "edges": 0, "priority_attainments": 0}
    for n in range(2, 13):
        for k in range(2, min(n, 5) + 1):
            lists = [tuple(range(r, n, k)) for r in range(k)]
            capacities = tuple(map(len, lists))

            @lru_cache(None)
            def exact(state):
                best = 0
                for r in range(k):
                    if state[r] == capacities[r]:
                        continue
                    token = lists[r][state[r]]
                    reward = sum(v < token for s in range(k) if s != r for v in lists[s][state[s]:])
                    nxt = list(state)
                    nxt[r] += 1
                    best = max(best, reward + exact(tuple(nxt)))
                    counts["edges"] += 1
                return best

            for state in itertools.product(*(range(cap + 1) for cap in capacities)):
                candidate = 0
                for r in range(k):
                    for s in range(r + 1, k):
                        a, b = capacities[r], capacities[s]
                        i, j = state[r], state[s]
                        assert a - b in (0, 1)
                        qa = (a - i) * (a + i - 2 * j - 1) // 2
                        qb = (b - j) * (b + j - 2 * i + 1) // 2
                        ea = sum(max(0, p - j) for p in range(i, a))
                        eb = sum(max(0, q + 1 - i) for q in range(j, b))
                        assert ea + eb == (a - i) * (b - j)
                        assert max(qa, qb) == max(ea, eb)
                        assert ea - eb == (i - j + a - b - 1) * min(a - i, b - j)
                        candidate += max(qa, qb)
                assert candidate == exact(state), (n, k, state)
                priority = sorted(range(k), key=lambda r: k * (state[r] + capacities[r] - 1) + 2 * r, reverse=True)
                order = tuple(v for r in priority for v in lists[r][state[r]:])
                assert len(inversions(order)) == candidate
                counts["priority_attainments"] += 1
                counts["states"] += 1
            counts["grids"] += 1
    return counts


def verify_single_cross_arc_price() -> dict[str, int]:
    from functools import lru_cache

    counts = {"cross_arc_instances": 0, "legal_states": 0}
    for b in range(1, 17):
        for a in (b, b + 1):
            for p in range(a):
                for q in range(b):
                    @lru_cache(None)
                    def exact(i, j):
                        counts["legal_states"] += 1
                        if i == a and j == b:
                            return 0
                        choices = []
                        if i < a:
                            choices.append(max(0, min(b, i) - j) + exact(i + 1, j))
                        if j < b and (j != q or i > p):
                            choices.append(max(0, min(a, j + 1) - i) + exact(i, j + 1))
                        assert choices
                        return max(choices)
                    closed = max(a * (a - 1) // 2, b * (b + 1) // 2 - (p + 1) * (b - q))
                    assert exact(0, 0) == closed, (a, b, p, q)
                    counts["cross_arc_instances"] += 1
    return counts


def verify_same_orientation_union_price() -> dict[str, int]:
    from functools import lru_cache

    counts = {"monotone_caps": 0, "bidirectional_actual_counterexamples": 0}
    def corridor_value(physical, lower, upper):
        @lru_cache(None)
        def value(i, previous):
            if i == len(physical):
                return 0
            return max(abs(x - physical[i]) + value(i + 1, x) for x in range(max(previous, lower[i]), upper[i] + 1))
        return value(0, 0)
    for b in range(1, 9):
        for a in (b, b + 1):
            for upper in itertools.combinations_with_replacement(range(b + 1), a):
                exact = corridor_value(tuple(range(a)), (0,) * a, upper)
                area = sum(b - u for u in upper)
                endpoint_a = a * (a - 1) // 2
                endpoint_b = b * (b + 1) // 2
                assert exact == max(endpoint_a, endpoint_b - area)
                assert exact == max(endpoint_a, sum(abs(u - i) for i, u in enumerate(upper)))
                counts["monotone_caps"] += 1
    assert corridor_value((0, 0, 100), (0, 0, 0), (10, 99, 100)) == 110
    assert max(sum(abs(v - p) for v, p in zip((0,) * k + (10, 99, 100)[k:], (0, 0, 100))) for k in range(4)) == 109
    # This bidirectional failure is realized by a real completed Shellsort history.
    initial = (0, 1, 3, 6, 2, 5, 7, 4)
    state, rows = initial, (0,) * 8
    for gap in (3, 2):
        state, rows = history_pass(state, rows, gap)
    assert state == (0, 1, 2, 4, 3, 5, 7, 6)
    lower, upper = [0] * 4, [4] * 4
    for i, a in enumerate(state[::2]):
        for j, b in enumerate(state[1::2]):
            if rows[a] & (1 << b):
                for r in range(i + 1):
                    upper[r] = min(upper[r], j)
            if rows[b] & (1 << a):
                for r in range(i, 4):
                    lower[r] = max(lower[r], j + 1)
    assert lower == [0, 1, 1, 4] and upper == [1, 1, 2, 4]
    assert corridor_value(tuple(range(4)), tuple(lower), tuple(upper)) == 3
    assert sum(abs(v - i) for i, v in enumerate(lower)) == sum(abs(v - i) for i, v in enumerate(upper)) == 2
    counts["bidirectional_actual_counterexamples"] += 1
    return counts


def verify_corridor_block_compression() -> dict[str, int]:
    from functools import lru_cache

    counts = {"corridors": 0, "compressed_blocks": 0, "general_physical_cases": 0}
    def compressed(physical, lower, upper):
        blocks = []
        i = 0
        while i < len(lower):
            j = i + 1
            while j < len(lower) and (lower[j], upper[j]) == (lower[i], upper[i]):
                j += 1
            blocks.append((i, j, lower[i], upper[i]))
            i = j
        levels = sorted(set(lower + upper))
        old = {z: 0 for z in levels}
        for left, right, lo, hi in blocks:
            new = {}
            prefix = -10**9
            for z in levels:
                prefix = max(prefix, old.get(z, -10**9))
                if lo <= z <= hi:
                    # This independent implementation counts weight directly;
                    # the general proof also permits prefix-sum evaluation.
                    new[z] = prefix + sum(abs(z - physical[i]) for i in range(left, right))
            old = new
        return max(old.values()) if blocks else 0, len(blocks)
    for m in range(1, 6):
        caps = tuple(itertools.combinations_with_replacement(range(m + 1), m))
        for lower in caps:
            for upper in caps:
                if any(a > b for a, b in zip(lower, upper)):
                    continue
                @lru_cache(None)
                def exact(i, previous):
                    if i == m:
                        return 0
                    return max(abs(x - i) + exact(i + 1, x) for x in range(max(previous, lower[i]), upper[i] + 1))
                result, blocks = compressed(tuple(range(m)), lower, upper)
                assert result == exact(0, 0)
                counts["corridors"] += 1
                counts["compressed_blocks"] += blocks
    for physical in itertools.combinations_with_replacement(range(4), 3):
        caps = tuple(itertools.combinations_with_replacement(range(4), 3))
        for lower in caps:
            for upper in caps:
                if any(a > b for a, b in zip(lower, upper)):
                    continue
                @lru_cache(None)
                def exact(i, previous):
                    if i == 3:
                        return 0
                    return max(abs(x - physical[i]) + exact(i + 1, x) for x in range(max(previous, lower[i]), upper[i] + 1))
                result, _ = compressed(physical, lower, upper)
                assert result == exact(0, 0)
                counts["general_physical_cases"] += 1
    return counts


def merge_paths(a: int, b: int, prefix: tuple[int, ...] = ()):
    if not a and not b:
        yield prefix
    if a:
        yield from merge_paths(a - 1, b, prefix + (0,))
    if b:
        yield from merge_paths(a, b - 1, prefix + (1,))


def verify_merge_flow(maximum_length: int) -> dict[str, int]:
    counts = {"paths": 0, "marked_cuts": 0, "insertion_moves": 0}
    for length in range(1, maximum_length + 1):
        a, b = (length + 1) // 2, length // 2
        for path in merge_paths(a, b):
            i = j = reward = 0
            rank_word = [0] * length
            order = []
            vertices = [(0, 0)]
            for rank, step in enumerate(path):
                if step == 0:
                    reward += max(0, min(b, i) - j)
                    token = 2 * i
                    i += 1
                else:
                    reward += max(0, min(a, j + 1) - i)
                    token = 2 * j + 1
                    j += 1
                order.append(token)
                rank_word[token] = rank
                vertices.append((i, j))
            x = tuple(rank_word)
            assert len(inversions(x)) == reward
            y, events = adjacent_chain_pass(x, 1)
            assert y == tuple(range(length)) and len(events) == reward
            for cut, (i, j) in enumerate(vertices):
                low = set(order[:cut])
                assert low == set(range(0, 2 * i, 2)) | set(range(1, 2 * j + 1, 2))
                # Both layers traverse complementary parts of the same unit grid flow.
                before_edges = list(zip(vertices[:cut], vertices[1 : cut + 1]))
                after_edges = list(zip(vertices[cut:], vertices[cut + 1 :]))
                assert before_edges + after_edges == list(zip(vertices, vertices[1:]))
                assert len(low) == i + j == cut
                counts["marked_cuts"] += 1
            counts["paths"] += 1
            counts["insertion_moves"] += len(events)
    return counts


def verify_spectral_patch_scales() -> dict[str, int]:
    from fractions import Fraction

    counts = {"fixed_patch_balances": 0, "visibility_covers": 0}
    for patches in range(1, 41):
        alpha = [Fraction(patches + 1 - i, patches + 2) for i in range(patches)]
        beta = [Fraction(2 * (i + 1), patches + 2) for i in range(patches)]
        target_power = Fraction(1, patches + 2)
        target_log = Fraction(patches, patches + 2)
        assert 1 - alpha[0] == target_power
        assert 1 - beta[0] == target_log
        for i in range(1, patches):
            assert alpha[i - 1] - alpha[i] == target_power
            assert 1 + beta[i - 1] - beta[i] == target_log
        assert alpha[-1] / 2 == target_power and beta[-1] / 2 == target_log
        counts["fixed_patch_balances"] += 1
    for low in range(4, 40):
        for high in range(low + 1, 300):
            exponent = high
            upper_exponents = []
            covered = set()
            while True:
                upper_exponents.append(exponent)
                covered.update(range((exponent + 1) // 2 + 1, exponent + 1))
                if (exponent + 1) // 2 + 1 <= low:
                    break
                exponent = (exponent + 1) // 2
            assert set(range(low, high + 1)) <= covered
            assert sum(upper_exponents) <= 2 * high + len(upper_exponents)
            counts["visibility_covers"] += 1
    return counts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=7)
    parser.add_argument("--rebirth-through", type=int, default=64)
    parser.add_argument("--known-correct-through", type=int, default=5)
    parser.add_argument("--history-envelope-through", type=int, default=6)
    parser.add_argument("--hole-bounds-through", type=int, default=14)
    parser.add_argument("--digit-moments-through", type=int, default=8)
    parser.add_argument("--pair-criterion-through", type=int, default=4)
    parser.add_argument("--compatible-through", type=int, default=4)
    parser.add_argument("--entropy-stalls-through", type=int, default=100)
    parser.add_argument("--rank-relaxation-through", type=int, default=5)
    parser.add_argument("--height-moments-through", type=int, default=6)
    parser.add_argument("--pass-height-link-through", type=int, default=5)
    parser.add_argument("--merge-flow-through", type=int, default=14)
    args = parser.parse_args()
    print({
        "elementary": verify_elementary(args.through),
        "rebirth": verify_rebirth(args.rebirth_through),
        "known_correct": verify_known_correct(args.known_correct_through),
        "history_envelope": verify_history_envelope(args.history_envelope_through),
        "weighted_holes": verify_weighted_hole_bounds(args.hole_bounds_through),
        "digit_moments": verify_digit_moments(args.digit_moments_through),
        "additive_pairs": verify_additive_pair_criterion(args.pair_criterion_through),
        "compatible_potential": verify_compatible_potential(args.compatible_through),
        "entropy_stalls": verify_entropy_stalls(args.entropy_stalls_through),
        "rank_relaxations": verify_rank_interval_and_fractional(args.rank_relaxation_through),
        "height_moments": verify_height_moment_embedding(args.height_moments_through),
        "pass_height_link": verify_pass_height_link(args.pass_height_link_through),
        "atomic_height_gain": verify_atomic_height_strict_gain(),
        "expected_nesting": verify_expected_nesting_certificate(),
        "full_height_histogram": verify_full_height_histogram(),
        "combined_threshold_nesting": verify_combined_threshold_nesting(),
        "sparse_threshold_transport": verify_sparse_threshold_transport(),
        "history_frontier_states": verify_history_frontier_state_bounds(),
        "common_birth_rank_green": verify_common_birth_rank_green(),
        "birth_packing_boundaries": verify_birth_green_packing_boundaries(),
        "round_robin_rank_potential": verify_round_robin_rank_potential(),
        "single_cross_arc_price": verify_single_cross_arc_price(),
        "same_orientation_union_price": verify_same_orientation_union_price(),
        "corridor_block_compression": verify_corridor_block_compression(),
        "merge_flow": verify_merge_flow(args.merge_flow_through),
        "spectral_patch_scales": verify_spectral_patch_scales(),
    })


if __name__ == "__main__":
    main()
