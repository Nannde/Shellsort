"""Whole-word common-rank path: independent actual-orbit verification.

No prior verifier imports. Adjacent threshold masks track the exact position
of a single numerical rank through every complete pass. Edge rewards count
that rank's lower-endpoint moves and its failed comparisons, without summing
binary moves over thresholds.
"""
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import json
import math
import random


def binary_low_sort(n, mask, q):
    result = 0
    for residue in range(min(n, q)):
        count = sum((mask >> i) & 1 for i in range(residue, n, q))
        for k in range(count):
            result |= 1 << (residue+k*q)
    return result


def marked_edge(n, word, low, v):
    assert not (low >> v & 1)
    moves = []
    failures = []
    positions = [v]
    marker = v
    state = low
    for q in word:
        residue = marker % q
        low_before = sum((state >> i) & 1 for i in range(residue, marker, q))
        earlier = marker // q
        moves.append(earlier-low_before)
        failures.append(int(low_before > 0))
        count = sum((state >> i) & 1 for i in range(residue, n, q))
        new_marker = residue+q*count
        new_state = binary_low_sort(n, state, q)
        assert binary_low_sort(n, state | (1 << marker), q) == new_state | (1 << new_marker)
        assert new_marker < n and not (new_state >> new_marker & 1)
        marker, state = new_marker, new_state
        positions.append(marker)
    return tuple(moves), tuple(failures), tuple(positions)


def actual_orbit(x, word):
    n = len(x)
    y = list(x)
    all_moves = []
    all_failures = []
    positions = [[0]*n]
    for i, rank in enumerate(y):
        positions[0][rank] = i
    for q in word:
        moves = [0]*n
        failures = [0]*n
        for end in range(q, n):
            rank = y[end]
            j = end
            while j >= q:
                if y[j-q] < y[j]:
                    failures[rank] += 1
                    break
                moves[rank] += 1
                y[j-q], y[j] = y[j], y[j-q]
                j -= q
        all_moves.append(moves)
        all_failures.append(failures)
        p = [0]*n
        for i, rank in enumerate(y):
            p[rank] = i
        positions.append(p)
    return all_moves, all_failures, positions


def fixed(x, gaps):
    return all(x[i] < x[i+g] for g in gaps for i in range(len(x)-g))


def exact_rank_dp(n, gaps, word, alpha, beta, edge_table=None):
    pred = [sum(1 << (v-g) for g in set(gaps) if g <= v) for v in range(n)]
    full = (1 << n)-1
    selected = {}

    @lru_cache(None)
    def value(low):
        if low == full:
            return 0
        best = -1
        for v in range(n):
            if low >> v & 1 or pred[v] & ~low:
                continue
            data = edge_table[low, v] if edge_table is not None else marked_edge(n, word, low, v)
            wm, ff, _ = data
            score = (alpha+beta)*sum(wm) + beta*sum(ff) + value(low | (1 << v))
            if score > best:
                best = score
                selected[low] = v
        assert best >= 0
        return best

    optimum = value(0)
    low = 0
    x = [None]*n
    for rank in range(n):
        v = selected[low]
        x[v] = rank
        low |= 1 << v
    assert fixed(x, gaps)
    moves, failures, _ = actual_orbit(x, word)
    total_w = sum(map(sum, moves))
    total_c = total_w+sum(map(sum, failures))
    assert alpha*total_w+beta*total_c == optimum
    return optimum, x, value.cache_info().currsize


def main():
    mask_updates = 0
    for n in range(1, 10):
        for low in range(1 << n):
            for v in range(n):
                if low >> v & 1:
                    continue
                for q in range(1, n+2):
                    marked_edge(n, (q,), low, v)
                    mask_updates += 1

    words = histories = rank_edge_uses = rank_pass_credits = dp_checks = 0
    separate_max_gap = None
    for n in range(2, 7):
        inputs = []
        for x in permutations(range(n)):
            order = [0]*n
            for v, rank in enumerate(x):
                order[rank] = v
            entrance_gaps = [r for r in range(2, n) if fixed(x, [r])]
            inputs.append((x, order, entrance_gaps))
        for length in range(4):
            for word in product(range(1, n+2), repeat=length):
                words += 1
                edge_table = {(low, v): marked_edge(n, word, low, v)
                              for low in range(1 << n) for v in range(n)
                              if not (low >> v & 1)}
                maxima = {r: [0, 0, 0] for r in range(2, n)}
                for x, order, entrance_gaps in inputs:
                    measured_w, measured_f, measured_p = actual_orbit(x, word)
                    low = 0
                    for rank, v in enumerate(order):
                        wm, ff, pp = edge_table[low, v]
                        assert wm == tuple(row[rank] for row in measured_w)
                        assert ff == tuple(row[rank] for row in measured_f)
                        assert pp == tuple(row[rank] for row in measured_p)
                        low |= 1 << v
                        rank_edge_uses += 1
                        rank_pass_credits += length
                    histories += 1
                    tw = sum(map(sum, measured_w))
                    tc = tw + sum(map(sum, measured_f))
                    assert sum(max(0, n-q) for q in word) <= tc <= tw+sum(max(0, n-q) for q in word)
                    for r in entrance_gaps:
                        maxima[r] = [max(a, b) for a, b in zip(maxima[r], (tw, tc, tw+tc))]
                for r, expected in maxima.items():
                    for index, (alpha, beta) in enumerate(((1, 0), (0, 1), (1, 1))):
                        value, _, states = exact_rank_dp(n, [r], word, alpha, beta, edge_table)
                        assert value == expected[index]
                        capacities = [(n-1-s)//r+1 for s in range(r)]
                        assert states <= math.prod(c+1 for c in capacities)
                        dp_checks += 1
                    if expected[0]+expected[1] > expected[2] and separate_max_gap is None:
                        separate_max_gap = dict(N=n, entrance_gap=r, word=word,
                                                max_moves=expected[0], max_comparisons=expected[1],
                                                max_joint_sum=expected[2])
        print(f'N={n}: every word of length<=3 over 1..N+1 and every permutation passed', flush=True)

    rng = random.Random(306)
    long_histories = 0
    for _ in range(200):
        n = rng.randrange(7, 61)
        x = list(range(n))
        rng.shuffle(x)
        word = [rng.randrange(1, n+4) for _ in range(rng.randrange(4, 21))]
        if rng.randrange(2):
            word += [1, 1]
        wm, ff, pp = actual_orbit(x, word)
        low = 0
        for rank in range(n):
            v = x.index(rank)
            w, f, p = marked_edge(n, word, low, v)
            assert w == tuple(row[rank] for row in wm)
            assert f == tuple(row[rank] for row in ff)
            assert p == tuple(row[rank] for row in pp)
            low |= 1 << v
        long_histories += 1

    bounded_width = []
    for n, r, word in [(40, 2, [17, 13, 7, 3, 1]),
                        (24, 3, [19, 11, 8, 5, 2, 1]),
                        (20, 4, [13, 9, 6, 3, 1]),
                        (18, 3, [11, 7, 2, 9, 4, 2, 1, 1])]:
        value, x, states = exact_rank_dp(n, [r], word, 1, 1)
        bounded_width.append(dict(N=n, entrance_gap=r, word=word,
                                  max_moves_plus_comparisons=value,
                                  reachable_ideal_states=states, maximizing_input=x))
    joint_witnesses = []
    for alpha, beta in [(1, 0), (0, 1), (1, 1)]:
        value, x, _ = exact_rank_dp(6, [4], [3, 2], alpha, beta)
        wm, ff, _ = actual_orbit(x, [3, 2])
        w = sum(map(sum, wm))
        c = w+sum(map(sum, ff))
        joint_witnesses.append(dict(alpha=alpha, beta=beta, optimum=value,
                                    input=x, moves=w, comparisons=c))
    result = dict(adjacent_binary_update_cases=mask_updates,
                  exhaustive_word_count=words, actual_permutation_histories=histories,
                  rank_edge_uses=rank_edge_uses, per_rank_per_pass_credits=rank_pass_credits,
                  exact_DP_against_exhaustive_checks=dp_checks,
                  longer_actual_histories=long_histories,
                  common_source_joint_objective_example=separate_max_gap,
                  common_source_joint_objective_witnesses=joint_witnesses,
                  polynomial_fixed_width_examples=bounded_width, passed=True)
    Path('scratch-root-whole-word-marked-rank-path-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
