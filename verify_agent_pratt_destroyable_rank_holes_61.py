"""Exact component-sorting stock ledgers and analytic rank-hole budgets.

New verifier; imports frozen Green geometry without changing registered files.
Finite examples audit formulas and reject structural shortcuts, not rates.
"""

from bisect import bisect_left
from collections import Counter

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph
from verify_agent_pratt_static_eligible_inventory_61 import pratt_word


def inv(state):
    ranks = sorted(state)
    return sum(state[a] > state[b] for j, a in enumerate(ranks) for b in ranks[j + 1:])


def internal_inv(ranks, state):
    ranks = sorted(ranks)
    return sum(state[a] > state[b] for j, a in enumerate(ranks) for b in ranks[j + 1:])


def sort_component(state, ranks):
    for r, p in zip(sorted(ranks), sorted(state[r] for r in ranks)):
        state[r] = p


def hole_weight(ranks):
    ranks = sorted(ranks)
    m = len(ranks)
    return 2 * sum((b - a - 1) * min(j, m - j)
                   for j, (a, b) in enumerate(zip(ranks, ranks[1:]), 1))


def check(h, totals):
    data = orbit(h)
    phases, f = green_wire_graph(data)
    parent = list(range(h))
    members = {r: {r} for r in range(h)}
    lo, hi = list(range(h)), list(range(h))
    state = dict(f)  # Current component minimum on FINAL physical slots.
    K0 = inv(state)

    def find(r):
        while parent[r] != r:
            parent[r] = parent[parent[r]]
            r = parent[r]
        return r

    merge_drop = pair_drop = hole_drop = local_budget = 0
    for q, phase in phases.items():
        for i, j in phase['edges']:
            a, b = find(i), find(j)
            if a == b or hi[a] <= lo[b]:
                continue
            A, B = members[a], members[b]
            union = A | B
            assert internal_inv(A, state) == internal_inv(B, state) == 0
            cross = sum((x < y) != (state[x] < state[y]) for x in A for y in B)
            uptake = 0
            rectangle_holes = 0
            for c in range(h):
                if c in union:
                    continue
                pA = sum(state[r] < state[c] for r in A)
                pB = sum(state[r] < state[c] for r in B)
                sA = sum(r < c for r in A)
                sB = sum(r < c for r in B)
                dA, dB = pA - sA, pB - sB
                amount = abs(dA) + abs(dB) - abs(dA + dB)
                assert amount >= 0
                assert amount == 2 * (min(pA + pB, sA + sB) - min(pA, sA) - min(pB, sB))
                uptake += amount
                in_rectangle = (min(union) < c < max(union)
                                and min(state[r] for r in union) < state[c] < max(state[r] for r in union))
                if amount:
                    assert dA * dB < 0 and in_rectangle
                rectangle_holes += in_rectangle
            before = inv(state)
            sort_component(state, union)
            drop = before - inv(state)
            assert drop == cross + uptake
            budget = cross + 2 * min(len(A), len(B)) * rectangle_holes
            assert drop <= budget
            merge_drop += drop
            pair_drop += cross
            hole_drop += uptake
            local_budget += budget
            parent[b] = a
            members[a] = union
            del members[b]
            lo[a], hi[a] = min(lo[a], lo[b]), max(hi[a], hi[b])
            totals['merge_formulas'] += 1
        # Actual values are read only for an invariant audit.
        snapshot = next(s for s in data['snapshots'] if s['q'] == q)
        for r, p in snapshot['after'].items():
            assert find(r) == find(phase['wire'][p])

    components = sorted(members.values(), key=min)
    Kact = inv(state)
    assert K0 - Kact == merge_drop == pair_drop + hole_drop
    assert pair_drop <= sum(len(A) * (len(A) - 1) // 2 for A in components)

    # Independently sort whole final components starting from the shadow.
    state = dict(f)
    internal = Q = outside_actual = whole_drop = weighted_span = 0
    max_diameter = max_holes = 0
    for A in components:
        ranks = sorted(A)
        m = len(A)
        component_inv = internal_inv(A, state)
        assert component_inv == internal_inv(A, f)
        outsides = 0
        uniform_outside = 0
        for c in range(h):
            if c in A:
                continue
            p = sum(state[r] < state[c] for r in A)
            s = bisect_left(ranks, c)
            u = sum(r < c and state[r] < state[c] for r in A)
            amount = 2 * (min(p, s) - u)
            assert 0 <= amount <= 2 * min(s, m - s, p, m - p)
            if amount:
                assert min(A) < c < max(A)
            outsides += amount
            uniform_outside += 2 * min(s, m - s)
        QA = hole_weight(A)
        assert uniform_outside == QA
        diameter = max(A) - min(A)
        holes = diameter + 1 - m
        assert QA <= m * holes
        before = inv(state)
        sort_component(state, A)
        drop = before - inv(state)
        assert drop == component_inv + outsides
        assert drop <= component_inv + QA <= m * diameter - m * (m - 1) // 2
        if holes == 0:
            assert outsides == 0 and drop == component_inv
        internal += component_inv
        Q += QA
        outside_actual += outsides
        whole_drop += drop
        weighted_span += m * diameter
        max_diameter = max(max_diameter, diameter)
        max_holes = max(max_holes, holes)
        totals['whole_component_formulas'] += 1
    assert inv(state) == Kact
    assert whole_drop == K0 - Kact == internal + outside_actual
    assert whole_drop <= internal + Q <= weighted_span
    totals['orbits'] += 1
    totals['rank_holes'] += sum(max(A) - min(A) + 1 - len(A) for A in components)
    result = {'h': h, 'K0_minus_Kact': K0 - Kact, 'internal_stock': internal,
              'actual_outside_uptake': outside_actual, 'rank_hole_budget': Q,
              'merge_cross_stock': pair_drop, 'merge_outside_uptake': hole_drop,
              'weighted_rank_diameter': weighted_span,
              'max_diameter': max_diameter, 'max_holes': max_holes,
              'components': len(components)}
    return result


def main():
    totals = Counter()
    for h in sorted(set(pratt_word(146)) - {1}):
        result = check(h, totals)
        if h in (27, 64, 81, 128):
            print(result)
    for h in (243, 512, 729, 1024):
        result = check(h, totals)
        print(result)
    assert totals['rank_holes'] > 0
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Exact stock ledgers and conditional rank-span bound; no universal asymptotic tail proved.')


if __name__ == '__main__':
    main()
