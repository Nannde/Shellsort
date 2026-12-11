"""Independent finite audit of exact single-center compatibility and its limit.

No imports from prior frozen verifiers. Exhausts all prefix gap subsets and
all original permutations through N=7. Matching witnesses use the full
physical-position DAG, including positions outside the current q-chain.
"""
from collections import deque
from itertools import permutations
from pathlib import Path
import json
import random


def semigroup(n, gaps):
    present = [False] * n
    present[0] = True
    for d in range(1, n):
        present[d] = any(g <= d and present[d-g] for g in gaps)
    return present


def degrees(x, q):
    result = [0] * len(x)
    for i in range(len(x)):
        for j in range(i+q, len(x), q):
            if x[i] > x[j]:
                result[i] += 1
                result[j] += 1
    return result


def insertion(x, q):
    y = list(x)
    moves = comparisons = 0
    for end in range(q, len(y)):
        j = end
        while j >= q:
            comparisons += 1
            if y[j-q] < y[j]:
                break
            y[j-q], y[j] = y[j], y[j-q]
            j -= q
            moves += 1
    return y, moves, comparisons


def fixed(x, gaps):
    return all(x[i] < x[i+g] for g in gaps for i in range(len(x)-g))


def center_graph(n, q, v, present):
    left = [a for a in range(1, v//q+1) if not present[a*q]]
    right = [b for b in range(1, (n-1-v)//q+1) if not present[b*q]]
    edges = {a: [b for b in right if present[(a+b)*q]] for a in left}
    return left, right, edges


def maximum_independent(left, right, edges):
    match_right = {}

    def augment(a, seen):
        for b in edges[a]:
            if b in seen:
                continue
            seen.add(b)
            if b not in match_right or augment(match_right[b], seen):
                match_right[b] = a
                return True
        return False

    for a in left:
        augment(a, set())
    match_left = {a: b for b, a in match_right.items()}
    # Alternating reachability from unmatched left vertices. The minimum
    # vertex cover is (left - seen_left) union seen_right.
    seen_left = set(left) - set(match_left)
    seen_right = set()
    queue = deque(seen_left)
    while queue:
        a = queue.popleft()
        for b in edges[a]:
            if match_left.get(a) == b or b in seen_right:
                continue
            seen_right.add(b)
            if b in match_right and match_right[b] not in seen_left:
                seen_left.add(match_right[b])
                queue.append(match_right[b])
    selected_left = seen_left
    selected_right = set(right) - seen_right
    assert not any(b in selected_right for a in selected_left for b in edges[a])
    alpha = len(selected_left) + len(selected_right)
    assert alpha == len(left) + len(right) - len(match_right)
    return alpha, selected_left, selected_right, len(match_right)


def toporanks(n, arcs):
    adjacency = [set() for _ in range(n)]
    indegree = [0] * n
    for u, v in arcs:
        if v not in adjacency[u]:
            adjacency[u].add(v)
            indegree[v] += 1
    queue = deque(v for v in range(n) if indegree[v] == 0)
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in sorted(adjacency[u]):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    if len(order) != n:
        return None
    x = [0] * n
    for rank, v in enumerate(order):
        x[v] = rank
    return x


def witness(n, gaps, q, v, selected_left, selected_right):
    arcs = {(i, i+g) for g in gaps for i in range(n-g)}
    arcs.update((v, v-a*q) for a in selected_left)
    arcs.update((v+b*q, v) for b in selected_right)
    return toporanks(n, arcs)


def chain_half_holes(n, q, present):
    bound_twice = 0
    for residue in range(min(q, n)):
        length = (n-1-residue)//q + 1
        holes = sum(not present[k*q] for k in range(1, length))
        bound_twice += length * holes
    return bound_twice


def brute_graph_alpha(left, right, edges):
    best = 0
    for mask in range(1 << len(left)):
        chosen = [a for j, a in enumerate(left) if mask >> j & 1]
        forbidden = {b for a in chosen for b in edges[a]}
        best = max(best, len(chosen) + len(right) - len(forbidden))
    return best


def main():
    prefix_sets = center_checks = actual_states = actual_passes = 0
    independent_sets = cyclic_rejections = 0
    separation = None
    final_gap_separation = None
    for n in range(2, 8):
        size = 1 << (n-1)
        actual_max_degrees = [[[0]*n for _ in range(n-1)] for _ in range(size)]
        actual_max_moves = [[0]*(n-1) for _ in range(size)]
        actual_max_sources = [[None]*(n-1) for _ in range(size)]
        # Independently enumerate ordinary permutations, then distribute each
        # to EVERY prefix subset whose generator inequalities it satisfies.
        for x in permutations(range(n)):
            fixed_mask = sum(1 << (g-1) for g in range(1, n) if fixed(x, [g]))
            all_degrees = [degrees(x, q) for q in range(1, n)]
            all_moves = [sum(ds)//2 for ds in all_degrees]
            for q, ds, moves in zip(range(1, n), all_degrees, all_moves):
                y, measured, comparisons = insertion(x, q)
                assert measured == moves and fixed(y, [q])
                assert moves <= comparisons <= moves+n-q
            mask = fixed_mask
            while True:
                actual_states += 1
                for qi, (ds, moves) in enumerate(zip(all_degrees, all_moves)):
                    actual_passes += 1
                    actual_max_degrees[mask][qi] = [
                        max(a, b) for a, b in zip(actual_max_degrees[mask][qi], ds)]
                    if actual_max_sources[mask][qi] is None or moves > actual_max_moves[mask][qi]:
                        actual_max_moves[mask][qi] = moves
                        actual_max_sources[mask][qi] = list(x)
                if mask == 0:
                    break
                mask = (mask-1) & fixed_mask
        for mask in range(size):
            prefix_sets += 1
            gaps = [g for g in range(1, n) if mask >> (g-1) & 1]
            present = semigroup(n, gaps)
            for q in range(1, n):
                predicted = []
                for v in range(n):
                    left, right, edges = center_graph(n, q, v, present)
                    alpha, chosen_l, chosen_r, matching = maximum_independent(left, right, edges)
                    assert alpha == brute_graph_alpha(left, right, edges)
                    assert alpha == actual_max_degrees[mask][q-1][v]
                    x = witness(n, gaps, q, v, chosen_l, chosen_r)
                    assert x is not None and fixed(x, gaps)
                    assert degrees(x, q)[v] == alpha
                    for g in gaps + list(reversed(gaps)) + gaps:
                        y, moves, _ = insertion(x, g)
                        assert y == x and moves == 0
                    predicted.append(alpha)
                    center_checks += 1
                    # Audit both directions of the graph criterion for ALL
                    # selected stars in these small center graphs.
                    for star_mask in range(1 << (len(left)+len(right))):
                        al = {a for j, a in enumerate(left) if star_mask >> j & 1}
                        br = {b for j, b in enumerate(right) if star_mask >> (len(left)+j) & 1}
                        independent = not any(b in br for a in al for b in edges[a])
                        z = witness(n, gaps, q, v, al, br)
                        assert (z is not None) == independent
                        if independent:
                            independent_sets += 1
                        else:
                            cyclic_rejections += 1
                envelope_twice = sum(predicted)
                upper_twice = chain_half_holes(n, q, present)
                exact = actual_max_moves[mask][q-1]
                assert 2*exact <= envelope_twice <= upper_twice
                if envelope_twice > 2*exact and (separation is None or envelope_twice/(2*exact) > separation['ratio']):
                    separation = dict(N=n, prefix=gaps, q=q, exact_max_moves=exact,
                                      degrees=predicted, envelope_twice=envelope_twice,
                                      ratio=envelope_twice/(2*exact),
                                      maximizing_input=actual_max_sources[mask][q-1])
                if q == 1 and envelope_twice//2 > exact and (final_gap_separation is None or envelope_twice/(2*exact) > final_gap_separation['ratio']):
                    final_gap_separation = dict(N=n, prefix=gaps, q=q,
                                               exact_max_moves=exact, degrees=predicted,
                                               envelope_twice=envelope_twice,
                                               ratio=envelope_twice/(2*exact),
                                               maximizing_input=actual_max_sources[mask][q-1])
        print(f'N={n}: all prefix subsets, center maxima, and star subsets passed', flush=True)

    # Nontrivial full-position witnesses on longer, nonunit-gap chains.
    rng = random.Random(304)
    random_checks = 0
    for _ in range(300):
        n = rng.randrange(8, 70)
        gaps = sorted(rng.sample(range(1, n), rng.randrange(0, min(n-1, 8)+1)))
        q = rng.randrange(1, n)
        present = semigroup(n, gaps)
        predicted = []
        for v in range(n):
            left, right, edges = center_graph(n, q, v, present)
            alpha, al, br, _ = maximum_independent(left, right, edges)
            x = witness(n, gaps, q, v, al, br)
            assert x is not None and fixed(x, gaps) and degrees(x, q)[v] == alpha
            ds = degrees(x, q)
            for u, degree in enumerate(ds):
                residue = u % q
                length = (n-1-residue)//q + 1
                holes = sum(not present[k*q] for k in range(1, length))
                assert degree <= holes
            predicted.append(alpha)
            random_checks += 1
        assert sum(predicted) <= chain_half_holes(n, q, present)

    assert separation is not None
    result = dict(exhaustive_N_max=7, prefix_sets=prefix_sets,
                  exact_center_checks=center_checks, actual_prefix_states=actual_states,
                  actual_q_passes=actual_passes,
                  independent_star_sets_realized=independent_sets,
                  conflicting_star_sets_rejected=cyclic_rejections,
                  longer_random_center_witnesses=random_checks,
                  finite_global_separation=separation,
                  finite_final_gap_separation=final_gap_separation,
                  asymptotic_scope='Analytic logarithmic separation uses established section116; no numerical expander search.',
                  passed=True)
    Path('scratch-root-exact-degree-compatibility-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
