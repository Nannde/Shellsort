"""Deterministic terminal reserve lower from hierarchical birth supports.

Independent new verifier; frozen whole-pass/source files are imported only.
No finite-data asymptotic inference.
"""

from collections import Counter
from itertools import permutations, product

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word


def suffix_components(physical, h, g):
    parent = {p: p for p in physical}

    def find(p):
        while parent[p] != p:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p

    # Boundary is AFTER birth g, so the remaining passes have q<g.
    for q in pratt_word(g):
        if q <= h:
            continue
        for p in physical:
            if p + q in parent:
                parent[find(p)] = find(p + q)
    parts = {}
    for p in physical:
        parts.setdefault(find(p), []).append(p)
    return sorted((tuple(sorted(v)) for v in parts.values()), key=lambda v: v[0])


def binary_reserve(left_positions, right_positions):
    return sum(r < l for l in left_positions for r in right_positions)


def green_wire_graph(data):
    """Fixed Green schedule and all potentially active nongreen gate edges."""
    physical = sorted(data['input'])
    M = max(physical)
    _, _, H = birth(M + 1)
    wire = dict(data['input'])
    initial = {r: p for p, r in data['input'].items()}
    phases = {}
    for snap in data['snapshots']:
        q = snap['q']
        green = set()
        for node in data['nodes']:
            if q > node['cut']:
                green.update(M - node['off'] - t for t in node['T'] if t and H[t] == q)
        assert green == {e['u'] for e in snap['events'] if e['green']}
        touched = {p for u in green for p in (u, u + q)}
        assert len(touched) == 2 * len(green)
        for u in green:
            wire[u], wire[u + q] = wire[u + q], wire[u]
        owner = {}
        for node in data['nodes']:
            if q <= node['cut']:
                continue
            old_ranks = {node['rank_lo']}
            for g, cid in node['children'].items():
                if g > q:
                    child = data['nodes'][cid]
                    old_ranks.update(range(child['rank_lo'], child['rank_hi']))
            old_support = {initial[r] for r in old_ranks}
            current_support = set()
            if q in node['children']:
                child = data['nodes'][node['children'][q]]
                current_support = {initial[r] for r in range(child['rank_lo'], child['rank_hi'])}
            current_after = {p + q for p in current_support}
            old_after = (old_support - current_after) | current_support
            assert old_after == {snap['after'][r] for r in old_ranks}
            for p in old_after:
                assert p not in owner
                owner[p] = node['id']
        edges = [(wire[u], wire[u + q]) for u in physical
                 if u + q in wire and u not in touched and u + q not in touched
                 and u in owner and owner.get(u + q) == owner[u]]
        for e in snap['events']:
            if not e['green']:
                assert e['u'] not in touched and e['v'] not in touched
                assert (wire[e['u']], wire[e['v']]) in edges
        phases[q] = {'wire': dict(wire), 'edges': edges}
    return phases, {w: p for p, w in wire.items()}


def suffix_wire_components(h, g, phases, final_slot):
    parent = list(range(h))

    def find(w):
        while parent[w] != w:
            parent[w] = parent[parent[w]]
            w = parent[w]
        return w

    for q, phase in phases.items():
        if q < g:
            for a, b in phase['edges']:
                parent[find(a)] = find(b)
    groups = {}
    for w in range(h):
        groups.setdefault(find(w), []).append(final_slot[w])
    return sorted((tuple(sorted(v)) for v in groups.values()), key=lambda v: v[0])


def activation_component_stock(data, phases, final_slot):
    """Rank-range feasibility merges, without reading actual extra outcomes."""
    h = data['h']
    parent = list(range(h))
    lo, hi = list(range(h)), list(range(h))

    def find(w):
        while parent[w] != w:
            parent[w] = parent[parent[w]]
            w = parent[w]
        return w

    blocked = merged = I_upper = I_actual = I_shadow = ambiguous_losses = B_cross = crossing_audits = 0
    snapshots = {s['q']: s for s in data['snapshots']}
    initial = {r: p for p, r in data['input'].items()}
    wire_before = dict(data['input'])
    for q, phase in phases.items():
        actual_before = {p: r for r, p in snapshots[q]['before'].items()}
        # Evaluate a signed source envelope before this phase's Green gates.
        # Component ranges refer to the actual moving ranks, not a shadow.
        for node in data['nodes']:
            if q not in node['children']:
                continue
            child = data['nodes'][node['children'][q]]
            old = {initial[r] for r in range(node['rank_lo'], child['rank_lo'])}
            current_before = {initial[r] for r in range(child['rank_lo'], child['rank_hi'])}
            current_after = {p + q for p in current_before}
            assert current_after <= old
            for v in current_after:
                for p in old - current_after:
                    if not v - q < p < v:
                        continue
                    a, b = find(wire_before[v]), find(wire_before[p])
                    envelope = -1 if hi[a] <= lo[b] else 1
                    actual_sign = 1 if actual_before[v] > actual_before[p] else -1
                    shadow_sign = 1 if wire_before[v] > wire_before[p] else -1
                    assert actual_sign <= envelope
                    assert shadow_sign <= envelope
                    I_upper += envelope
                    I_actual += actual_sign
                    I_shadow += shadow_sign
                    ambiguous_losses += shadow_sign < envelope
                    crossing_audits += 1
            old_after = (old - current_after) | current_before
            B_cross += binary_reserve(old_after, current_after)
        for i, j in phase['edges']:
            a, b = find(i), find(j)
            if a == b:
                continue
            if hi[a] <= lo[b]:
                blocked += 1
                continue
            parent[b] = a
            lo[a], hi[a] = min(lo[a], lo[b]), max(hi[a], hi[b])
            merged += 1
        wire = phase['wire']
        # Exact actual audit uses values only to check the deterministic claim.
        for r, p in snapshots[q]['after'].items():
            assert find(r) == find(wire[p])
        wire_before = wire
    components = {}
    for w in range(h):
        components.setdefault(find(w), []).append(w)
    minimum = {}
    for comp in components.values():
        for p, r in zip(sorted(final_slot[w] for w in comp), sorted(comp)):
            minimum[r] = p
    lower = sum(minimum[a] > minimum[b] for a in range(h) for b in range(a + 1, h))
    actual_final = data['snapshots'][-1]['after']
    terminal = sum(actual_final[a] > actual_final[b] for a in range(h) for b in range(a + 1, h))
    dissipation = I_actual + B_cross - terminal
    source_envelope = I_upper + B_cross - lower
    shadow_stock = sum(final_slot[a] > final_slot[b] for a in range(h) for b in range(a + 1, h))
    assert I_shadow + B_cross == shadow_stock
    assert I_upper - I_shadow == 2 * ambiguous_losses
    assert source_envelope == 2 * ambiguous_losses + shadow_stock - lower
    assert shadow_stock >= lower
    extras = sum(not e['green'] for e in data['swaps'])
    assert extras <= dissipation <= source_envelope
    return {'K': lower, 'components': len(components), 'blocked': blocked, 'merged': merged,
            'I_upper': I_upper, 'I_actual': I_actual, 'B_cross': B_cross,
            'I_shadow': I_shadow, 'shadow_stock': shadow_stock, 'ambiguous_losses': ambiguous_losses,
            'D': dissipation, 'source': source_envelope, 'crossings': crossing_audits}


def component_lower(components, left_support, right_support):
    assert left_support.isdisjoint(right_support)
    min_left, min_right = set(), set()
    for comp in components:
        nl = len(left_support.intersection(comp))
        nr = len(right_support.intersection(comp))
        assert nl + nr <= len(comp)
        min_left.update(comp[:nl])
        if nr:
            min_right.update(comp[-nr:])
    return binary_reserve(min_left, min_right), min_left, min_right


def comb_nodes(data):
    """One binary rank-tree node per recursive child (old prefix | child)."""
    out = []
    for node in data['nodes']:
        for g, cid in node['children'].items():
            child = data['nodes'][cid]
            left = set(range(node['rank_lo'], child['rank_lo']))
            right = set(range(child['rank_lo'], child['rank_hi']))
            out.append({'parent': node['id'], 'g': g, 'left': left, 'right': right})
    return out


def check(h, totals):
    data = orbit(h)
    physical = sorted(data['input'])
    initial = {r: p for p, r in data['input'].items()}
    snapshots = {s['q']: s for s in data['snapshots']}
    final = data['snapshots'][-1]['after']
    wire_phases, final_slot = green_wire_graph(data)
    tree = comb_nodes(data)
    assert len(tree) == h - 1
    coverage = Counter()
    for v in tree:
        for a in v['left']:
            for b in v['right']:
                coverage[a, b] += 1
    assert len(coverage) == h * (h - 1) // 2
    assert all(n == 1 and a < b for (a, b), n in coverage.items())

    cache, wire_cache = {}, {}
    K = K_physical = K_wire = actual = positive = 0
    root_level_K = 0
    for v in tree:
        g, left, right = v['g'], v['left'], v['right']
        before, after = snapshots[g]['before'], snapshots[g]['after']
        original_left = {initial[r] for r in left}
        original_right = {initial[r] for r in right}
        assert original_left == {before[r] for r in left}
        assert original_right == {before[r] for r in right}
        rs = {p + g for p in original_right}
        assert rs <= original_left
        ls = (original_left - rs) | original_right
        assert ls == {after[r] for r in left}
        assert rs == {after[r] for r in right}
        if g not in cache:
            cache[g] = suffix_components(physical, h, g)
        comps = cache[g]
        lower, min_left, min_right = component_lower(comps, ls, rs)
        for comp in comps:
            assert len(ls.intersection(comp)) == sum(final[r] in comp for r in left)
            assert len(rs.intersection(comp)) == sum(final[r] in comp for r in right)
        reserve = binary_reserve({final[r] for r in left}, {final[r] for r in right})
        assert lower <= reserve
        if g not in wire_cache:
            wire_cache[g] = suffix_wire_components(h, g, wire_phases, final_slot)
        wire_comps = wire_cache[g]
        wire = wire_phases[g]['wire']
        final_ls = {final_slot[wire[p]] for p in ls}
        final_rs = {final_slot[wire[p]] for p in rs}
        wire_lower, _, _ = component_lower(wire_comps, final_ls, final_rs)
        for comp in wire_comps:
            assert len(final_ls.intersection(comp)) == sum(final[r] in comp for r in left)
            assert len(final_rs.intersection(comp)) == sum(final[r] in comp for r in right)
        assert wire_lower <= reserve
        node_lower = max(lower, wire_lower)
        K += node_lower
        K_physical += lower
        K_wire += wire_lower
        actual += reserve
        positive += node_lower > 0
        root_level_K += node_lower if v['parent'] == 0 else 0
    inv_final = sum(final[a] > final[b] for a in range(h) for b in range(a + 1, h))
    assert actual == inv_final and K <= inv_final
    active = activation_component_stock(data, wire_phases, final_slot)
    assert active['K'] <= inv_final
    totals.update(activation_blocked_gates=active['blocked'], activation_merges=active['merged'],
                  activation_components=active['components'], source_crossings=active['crossings'])
    totals.update(orbits=1, tree_nodes=len(tree), positive_nodes=positive,
                  suffix_graphs=len(cache), conserved_component_pairs=sum(len(c) for c in cache.values()))
    return {'h': h, 'K': K, 'K_physical': K_physical, 'K_wire': K_wire,
            'K_activation': active['K'], 'activation_components': active['components'],
            'I_actual': active['I_actual'], 'I_upper': active['I_upper'],
            'B_cross': active['B_cross'], 'D': active['D'], 'source': active['source'],
            'shadow_stock': active['shadow_stock'], 'ambiguous_losses': active['ambiguous_losses'],
            'C': data['certificate'],
            'root_level_K': root_level_K,
            'terminal': inv_final, 'positive_nodes': positive}


def exhaustive_component_audit(totals):
    """Audit the geometric minimum independently over all ternary states."""
    # All pair partitions and two interleaving triples; includes filler ranks.
    partitions = [((0, 2), (1, 3)), ((0, 3), (1, 2)),
                  ((0, 2, 4), (1, 3, 5)), ((0, 3, 5), (1, 2, 4))]
    for comps in partitions:
        positions = sorted(p for c in comps for p in c)
        for labels in product(range(3), repeat=len(positions)):
            at = dict(zip(positions, labels))  # 0 left, 1 filler, 2 right.
            left = {p for p in positions if at[p] == 0}
            right = {p for p in positions if at[p] == 2}
            lower, _, _ = component_lower(comps, left, right)
            choices = [set(permutations(at[p] for p in c)) for c in comps]
            minimum = None
            for ways in product(*choices):
                trial = {p: label for comp, way in zip(comps, ways) for p, label in zip(comp, way)}
                reserve = binary_reserve({p for p in positions if trial[p] == 0},
                                         {p for p in positions if trial[p] == 2})
                minimum = reserve if minimum is None else min(minimum, reserve)
                totals['ternary_component_states'] += 1
            assert lower == minimum
            totals['ternary_minima'] += 1


def main():
    totals = Counter()
    exhaustive_component_audit(totals)
    for h in sorted(set(pratt_word(146)) - {1}):
        result = check(h, totals)
        if h in (16, 27, 64, 81, 128):
            print(result)
    for h in (243, 512, 729, 1024):
        result = check(h, totals)
        print(result)
        if h == 243:
            assert result['source'] == 984 > result['C'] == 741
    assert totals['positive_nodes'] > 0
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Deterministic terminal-stock/source bounds; no source-tail or asymptotic cost rate proved.')


if __name__ == '__main__':
    main()
