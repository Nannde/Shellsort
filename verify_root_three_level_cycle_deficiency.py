"""Independent finite three-level theorem: Phi(h,q,3q)=3q-2gcd(h,q).

Audits every deletion of ONE reverse candidate via an explicit old/adjacent
rotation cycle or its long-edge shortcut. Attainers are modular rank clocks.
Small max values are independently checked by h-list rank dynamic programming.
"""
from functools import lru_cache
from math import gcd
from pathlib import Path
import json


def pass_cost(x, q):
    y = list(x)
    w = c = 0
    for end in range(q, len(y)):
        key = y[end]
        j = end
        while j >= q:
            c += 1
            if y[j-q] < key:
                break
            y[j] = y[j-q]
            j -= q
            w += 1
        y[j] = key
    return y, w, c


def rotation_cycle(q, h, delta):
    p = h+q
    vertices = []
    seen = set()
    i = 0
    while i not in seen:
        seen.add(i)
        vertices.append(delta+i)
        i = i+h if i < q else i-q
    assert i == 0 and len(vertices) == p
    return vertices


def avoid_one(q, h, forbidden):
    n = 3*q
    u, v = forbidden
    if u-v == 2*q:
        cycle = rotation_cycle(q, h, 0)
    else:
        assert u-v == q
        # Put the forbidden adjacent reverse edge into a pair of consecutive
        # reverse-q steps on a translated h+q rotation interval.
        if u < 2*q:
            start = u+q
        else:
            start = u
        lower = max(0, start-(h+q)+1)
        upper = min(2*q-h, start-2*q)
        assert lower <= upper
        cycle = rotation_cycle(q, h, lower)
        k = cycle.index(start)
        assert cycle[(k+1) % len(cycle)] == start-q
        assert cycle[(k+2) % len(cycle)] == start-2*q
        # Replace the two consecutive adjacent reverse edges by the
        # distance-2q reverse candidate, removing their middle vertex.
        removed = cycle[(k+1) % len(cycle)]
        cycle = [vertex for vertex in cycle if vertex != removed]
    assert len(cycle) == len(set(cycle)) and len(cycle) >= 2
    for a, b in zip(cycle, cycle[1:]+cycle[:1]):
        assert 0 <= a < n and 0 <= b < n
        assert (a, b) != forbidden
        assert b-a == h or a-b in (q, 2*q)
    return cycle


def coprime_source(q, h):
    assert q < h < 2*q and gcd(q, h) == 1
    p = h+q
    v = 2*q-h
    inverse = pow(h, -1, p)
    scores = [((i-v)*inverse) % p for i in range(3*q)]
    order = sorted(range(3*q), key=lambda i: (scores[i], i))
    x = [0]*(3*q)
    for rank, i in enumerate(order):
        x[i] = rank
    assert all(x[i] < x[i+h] for i in range(3*q-h))
    local = []
    for r in range(q):
        chain = [x[r], x[r+q], x[r+2*q]]
        local.append(sum(chain[i] > chain[j] for i in range(3) for j in range(i+1, 3)))
    assert local[v] == 1 and all(value == 3 for r, value in enumerate(local) if r != v)
    assert local.count(1) == 1
    return x


def general_source(q, h):
    g = gcd(q, h)
    base = coprime_source(q//g, h//g)
    x = [None]*(3*q)
    for r in range(g):
        for k, rank in enumerate(base):
            x[r+g*k] = len(base)*r+rank
    return x


def exact_h_sorted_max(q, h):
    n = 3*q
    capacities = tuple(len(range(r, n, h)) for r in range(h))

    @lru_cache(None)
    def dp(a):
        if a == capacities:
            return 0
        low = {r+h*k for r, count in enumerate(a) for k in range(count)}
        best = 0
        for r, count in enumerate(a):
            if count == capacities[r]:
                continue
            v = r+h*count
            reward = sum(u not in low for u in range(v % q, v, q))
            nxt = list(a)
            nxt[r] += 1
            best = max(best, reward+dp(tuple(nxt)))
        return best
    value = dp((0,)*h)
    return value, dp.cache_info().currsize


def main():
    cycle_cases = sources = positions = 0
    for q in range(2, 81):
        for h in range(q+1, 2*q):
            if gcd(q, h) == 1:
                # Candidate reverse edges are exactly the three pairs in
                # each length-three q-chain.
                candidates = [(r+q, r) for r in range(q)]
                candidates += [(r+2*q, r+q) for r in range(q)]
                candidates += [(r+2*q, r) for r in range(q)]
                for forbidden in candidates:
                    avoid_one(q, h, forbidden)
                    cycle_cases += 1
            x = general_source(q, h)
            assert sorted(x) == list(range(3*q))
            assert all(x[i] < x[i+h] for i in range(3*q-h))
            y, moves, comparisons = pass_cost(x, q)
            assert moves == 3*q-2*gcd(q, h)
            assert comparisons == 3*q
            assert all(y[i] < y[i+q] for i in range(2*q))
            assert moves <= comparisons <= moves+2*q
            original = x[:]
            for r in range(h):
                sites = list(range(r, 3*q, h))
                for site, rank in zip(sites, reversed([x[i] for i in sites])):
                    original[site] = rank
            entering, first_moves, first_comparisons = pass_cost(original, h)
            ah = 3*q-h+max(0, 3*q-2*h)
            assert entering == x and first_moves == first_comparisons == ah
            assert first_moves+moves == ah+3*q-2*gcd(q, h)
            assert first_comparisons+comparisons == ah+3*q
            sources += 1
            positions += 3*q
        if q in (8, 20, 40, 80):
            print(f'q<={q}: explicit deletion cycles and actual modular sources passed', flush=True)
    dp_cases = dp_states = 0
    rows = []
    for q in range(2, 9):
        for h in range(q+1, 2*q):
            value, states = exact_h_sorted_max(q, h)
            g = gcd(q, h)
            assert value == 3*q-2*g
            dp_cases += 1
            dp_states += states
            rows.append(dict(N=3*q, h=h, q=q, gcd=g, exact_max_moves=value))
    result = dict(coprime_one_candidate_deletion_cycles=cycle_cases,
                  actual_modular_attaining_inputs=sources,
                  actual_attaining_input_positions=positions,
                  independent_exact_max_DP_cases=dp_cases,
                  independent_DP_states=dp_states, exact_small_maxima=rows,
                  passed=True,
                  exact_full_two_pass_attainers=sources,
                  scope='Sharp one-pass Fix(h) maximum and paid full two-pass (h,q) maximum for N=3q,q<h<2q; no long-word optimum claim.')
    Path('scratch-root-three-level-cycle-deficiency-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k != 'exact_small_maxima'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
