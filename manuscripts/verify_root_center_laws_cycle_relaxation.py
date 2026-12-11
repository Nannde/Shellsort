"""Independent audit of full unary-center laws plus every cycle cut.

The analytic universal feasible point has each reverse-hole marginal 1/2.
Local laws are distributions of EXACT stars, rather than merely selections
that a witness realizes as a subset of its inversions.
"""
from collections import deque
from functools import lru_cache
from pathlib import Path
import json


def semigroup(n, gaps):
    s = [False]*n
    s[0] = True
    for d in range(1, n):
        s[d] = any(g <= d and s[d-g] for g in gaps)
    return s


def rank_assignment(n, arcs):
    successors = [set() for _ in range(n)]
    indegrees = [0]*n
    for u, v in arcs:
        if v not in successors[u]:
            successors[u].add(v)
            indegrees[v] += 1
    queue = deque(v for v in range(n) if indegrees[v] == 0)
    x = [None]*n
    rank = 0
    while queue:
        u = queue.popleft()
        x[u] = rank
        rank += 1
        for v in sorted(successors[u]):
            indegrees[v] -= 1
            if indegrees[v] == 0:
                queue.append(v)
    assert rank == n
    return x


def exact_star_witness(n, gaps, q, v, s, left_only):
    arcs = {(i, i+g) for g in gaps for i in range(n-g)}
    for u in range(v % q, n, q):
        if u == v:
            continue
        hole = not s[abs(u-v)]
        inverted = hole and ((u < v) == left_only)
        lo, hi = sorted((u, v))
        arcs.add((hi, lo) if inverted else (lo, hi))
    x = rank_assignment(n, arcs)
    assert all(x[i] < x[i+g] for g in gaps for i in range(n-g))
    pattern = {}
    for u in range(v % q, n, q):
        if u == v:
            continue
        lo, hi = sorted((u, v))
        inverted = x[lo] > x[hi]
        expected = not s[hi-lo] and ((u < v) == left_only)
        assert inverted == expected
        if not s[hi-lo]:
            pattern[(hi, lo)] = int(inverted)
    return pattern


def every_simple_cycle(n, old, reverse):
    adj = [[] for _ in range(n)]
    for u, v in old | reverse:
        adj[u].append(v)
    # The smallest vertex is the canonical start, avoiding rotations.
    for start in range(n):
        def walk(u, seen, k):
            for v in adj[u]:
                kk = k + int((u, v) in reverse)
                if v == start:
                    yield kk
                elif v > start and v not in seen:
                    yield from walk(v, seen | {v}, kk)
        yield from walk(start, {start}, 0)


def exact_stage_dp(n, gaps, q):
    pred = [sum(1 << (v-g) for g in gaps if g <= v) for v in range(n)]
    earlier = [sum(1 << u for u in range(v) if (v-u) % q == 0) for v in range(n)]
    choices = {}

    @lru_cache(None)
    def best(mask):
        if mask == 0:
            return 0
        value = -1
        for v in range(n):
            if mask >> v & 1 and not (pred[v] & mask):
                score = (earlier[v] & mask).bit_count() + best(mask ^ (1 << v))
                if score > value:
                    value = score
                    choices[mask] = v
        assert value >= 0
        return value

    mask = (1 << n)-1
    value = best(mask)
    x = [None]*n
    for rank in range(n):
        v = choices[mask]
        x[v] = rank
        mask ^= 1 << v
    assert all(x[i] < x[i+g] for g in gaps for i in range(n-g))
    y = x[:]
    moves = 0
    for end in range(q, n):
        j = end
        while j >= q and y[j-q] > y[j]:
            y[j-q], y[j] = y[j], y[j-q]
            moves += 1
            j -= q
    assert moves == value
    return value, x, best.cache_info().currsize


def main():
    center_cases = cycle_cases = graph_cases = 0
    least_reverse_edges = None
    for n in range(2, 9):
        for mask in range(1 << (n-1)):
            gaps = [g for g in range(1, n) if mask >> (g-1) & 1]
            s = semigroup(n, gaps)
            old = {(i, j) for i in range(n) for j in range(i+1, n) if s[j-i]}
            for q in range(1, n):
                reverse = {(j, i) for i in range(n) for j in range(i+q, n, q) if not s[j-i]}
                edge_marginal_twice = {e: [] for e in reverse}
                for v in range(n):
                    p0 = exact_star_witness(n, gaps, q, v, s, True)
                    p1 = exact_star_witness(n, gaps, q, v, s, False)
                    assert set(p0) == set(p1)
                    for e in p0:
                        assert p0[e] + p1[e] == 1
                        edge_marginal_twice[e].append(p0[e]+p1[e])
                    center_cases += 1
                assert all(values == [1, 1] for values in edge_marginal_twice.values())
                graph_cases += 1
                if n <= 6:
                    for k in every_simple_cycle(n, old, reverse):
                        assert k >= 2 and k <= 2*(k-1)
                        least_reverse_edges = k if least_reverse_edges is None else min(k, least_reverse_edges)
                        cycle_cases += 1
        print(f'N={n}: exact local-star distributions and edge consistency passed', flush=True)

    examples = []
    for n, gaps, q in [(5, [2], 3), (7, [2], 1), (9, [7, 6, 4], 1), (10, [5, 3], 1)]:
        s = semigroup(n, gaps)
        u = sum(n-d for d in range(q, n, q) if not s[d])
        exact, x, dp_states = exact_stage_dp(n, gaps, q)
        examples.append(dict(N=n, prefix=gaps, q=q, hole_inventory=u,
                             half_point_objective=u/2, exact_max_moves=exact,
                             actual_maximizer=x, dp_states=dp_states))
    assert examples[-1]['half_point_objective'] == 13
    assert examples[-1]['exact_max_moves'] == 12
    result = dict(local_center_laws_checked=center_cases,
                  full_graph_cases=graph_cases,
                  simple_cycles_checked_through_N6=cycle_cases,
                  minimum_reverse_edges_per_cycle=least_reverse_edges,
                  exact_DP_examples=examples, passed=True,
                  scope='All unary incident-inversion laws plus shared edge marginals and all standard directed-cycle cuts; excludes higher-center joint laws and rank-distribution constraints.')
    Path('scratch-root-center-laws-cycle-relaxation-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
