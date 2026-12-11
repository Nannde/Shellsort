"""Independent adjacent-rank, first-common-chain cost/curl audit."""
from itertools import permutations, product
from pathlib import Path
import json
import random


def actual_states(x, word):
    y = list(x)
    states = [tuple(y)]
    moves = []
    comparisons = []
    records = []
    for q in word:
        wm = cc = rr = 0
        for end in range(q, len(y)):
            key = y[end]
            j = end
            while j >= q:
                cc += 1
                if y[j-q] < key:
                    break
                y[j] = y[j-q]
                j -= q
                wm += 1
            y[j] = key
            if end >= q and j < q:
                rr += 1
        assert cc == wm+max(0, len(y)-q)-rr
        moves.append(wm)
        comparisons.append(cc)
        records.append(rr)
        states.append(tuple(y))
    return states, moves, comparisons, records


def audit_pair(x, word, rank):
    y = list(x)
    a0, b0 = y.index(rank), y.index(rank+1)
    y[a0], y[b0] = y[b0], y[a0]
    xs, xw, xc, xr = actual_states(x, word)
    ys, yw, yc, yr = actual_states(y, word)
    hit = None
    sign = chi = 0
    for j, q in enumerate(word):
        a, b = xs[j].index(rank), xs[j].index(rank+1)
        if hit is None:
            assert all(z == rank+1 if t == rank else z == rank if t == rank+1 else z == t
                       for t, z in zip(xs[j], ys[j]))
            if a % q == b % q:
                hit = j
                sign = 1 if a < b else -1
                last = max(a, b)
                chi = int(any(xs[j][u] < rank for u in range(a % q, last, q)))
        dw, dc, dr = yw[j]-xw[j], yc[j]-xc[j], yr[j]-xr[j]
        if j == hit:
            assert (dw, dc, dr) == (sign, sign*chi, sign*(1-chi))
            assert xs[j+1] == ys[j+1]
        else:
            assert dw == dc == dr == 0
            if hit is not None:
                assert xs[j+1] == ys[j+1]
    assert sum(yw)-sum(xw) == sign
    assert sum(yc)-sum(xc) == sign*chi
    assert sum(yr)-sum(xr) == sign*(1-chi)
    if hit is None:
        assert sign == chi == 0
    return dict(N=len(x), word=list(word), rank=rank, first_common_pass=hit,
                first_common_gap=word[hit] if hit is not None else None,
                initial_small_before_large=a0 < b0,
                delta_moves=sign, delta_comparisons=sign*chi,
                delta_records=sign*(1-chi), lower_predecessor_present=bool(chi),
                input=list(x), swapped_input=y,
                moves=(sum(xw), sum(yw)), comparisons=(sum(xc), sum(yc)))


def edge_cost(n, word, low, marker):
    # Separate binary implementation; this checks the rank-grid square
    # identity, rather than assuming it from the actual full-array pair.
    w = c = 0
    for q in word:
        residue = marker % q
        earlier_low = sum(low[u] for u in range(residue, marker, q))
        step = marker//q-earlier_low
        w += step
        c += step+int(earlier_low > 0)
        new_low = [False]*n
        for r in range(min(q, n)):
            count = sum(low[u] for u in range(r, n, q))
            for k in range(count):
                new_low[r+k*q] = True
            if r == residue:
                new_marker = r+q*count
        marker, low = new_marker, new_low
    return w, c


def square_cost(n, word, low, u, v):
    w0, c0 = edge_cost(n, word, low, u)
    lower_u = low[:]
    lower_u[u] = True
    w1, c1 = edge_cost(n, word, lower_u, v)
    w2, c2 = edge_cost(n, word, low, v)
    lower_v = low[:]
    lower_v[v] = True
    w3, c3 = edge_cost(n, word, lower_v, u)
    return w0+w1-w2-w3, c0+c1-c2-c3


def actual_interior_triples(x, word):
    y = list(x)
    triples = moves = 0
    for q in word:
        for end in range(q, len(y)):
            j = end
            while j >= q and y[j-q] > y[j]:
                a, b = y[j-q], y[j]
                triples += sum(b < y[u] < a for u in range(j-q+1, j))
                y[j-q], y[j] = y[j], y[j-q]
                j -= q
                moves += 1
    return y, moves, triples


def reduced_rank_sort_flips(x, word, choose_last):
    y = list(x)
    steps = flips = 0
    while y != sorted(y):
        available = [t for t in range(len(y)-1) if y.index(t) > y.index(t+1)]
        rank = available[-1] if choose_last else available[0]
        data = audit_pair(y, word, rank)
        assert data['first_common_pass'] is not None
        flips += int(data['delta_moves'] == 1)
        y = data['swapped_input']
        steps += 1
    return steps, flips


def main():
    cases = collisions = never_meet = comparison_unit = comparison_zero = 0
    orientation_flip = None
    orientation_flip_with_comparison = None
    square_checks = 0
    for n in range(2, 7):
        max_length = 3 if n <= 5 else 2
        for length in range(max_length+1):
            for word in product(range(1, n+2), repeat=length):
                for x in permutations(range(n)):
                    for rank in range(n-1):
                        data = audit_pair(x, word, rank)
                        cases += 1
                        hit = data['first_common_pass']
                        if hit is None:
                            never_meet += 1
                        else:
                            collisions += 1
                            comparison_unit += int(data['lower_predecessor_present'])
                            comparison_zero += int(not data['lower_predecessor_present'])
                            initial_sign = 1 if data['initial_small_before_large'] else -1
                            if initial_sign != data['delta_moves']:
                                if orientation_flip is None:
                                    orientation_flip = data
                                if data['lower_predecessor_present'] and orientation_flip_with_comparison is None:
                                    orientation_flip_with_comparison = data
                        # Exhaust all rank squares implicitly via each
                        # permutation's two adjacent rank positions.
                        if n <= 4:
                            low = [t < rank for t in x]
                            u, v = x.index(rank), x.index(rank+1)
                            dw, dc = square_cost(n, word, low, u, v)
                            assert (dw, dc) == (-data['delta_moves'], -data['delta_comparisons'])
                            square_checks += 1
        print(f'N={n}: actual first-collision pairs through length{max_length} passed', flush=True)

    rng = random.Random(307)
    long_cases = 0
    for _ in range(1000):
        n = rng.randrange(7, 61)
        x = list(range(n))
        rng.shuffle(x)
        word = [rng.randrange(1, n+4) for _ in range(rng.randrange(3, 21))]
        if rng.randrange(2):
            word += [1, 1]
        rank = rng.randrange(n-1)
        data = audit_pair(x, word, rank)
        low = [t < rank for t in x]
        dw, dc = square_cost(n, word, low, x.index(rank), x.index(rank+1))
        assert (dw, dc) == (-data['delta_moves'], -data['delta_comparisons'])
        long_cases += 1

    bridge_cases = 0
    for n in range(2, 6):
        for word in product(range(1, n+1), repeat=2):
            word = word+(1,)
            for x in permutations(range(n)):
                output, wm, triples = actual_interior_triples(x, word)
                inv = sum(x[i] > x[j] for i in range(n) for j in range(i+1, n))
                steps0, flips0 = reduced_rank_sort_flips(x, word, False)
                steps1, flips1 = reduced_rank_sort_flips(x, word, True)
                assert output == list(range(n))
                assert steps0 == steps1 == inv
                assert flips0 == flips1 == triples == (inv-wm)//2
                assert wm == inv-2*triples
                bridge_cases += 1

    assert orientation_flip is not None and orientation_flip_with_comparison is not None
    result = dict(exhaustive_adjacent_rank_pairs=cases,
                  first_common_chain_cases=collisions, no_common_chain_cases=never_meet,
                  nonzero_comparison_differences=comparison_unit,
                  zero_comparison_differences_at_collision=comparison_zero,
                  independent_rank_square_checks=square_checks,
                  longer_random_pairs_and_squares=long_cases,
                  two_reduced_rank_paths_equal_actual_triple_traffic=bridge_cases,
                  earliest_orientation_flip=orientation_flip,
                  earliest_orientation_flip_affecting_comparisons=orientation_flip_with_comparison,
                  passed=True)
    Path('scratch-root-first-collision-rank-curl-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
