"""Exact whole-pass old-pool ledger on independent recursive-input orbits.

Finite semantic audit, not an asymptotic growth experiment.  Imports the
independent lineage interface without editing its constructor or verifiers.
"""

from collections import Counter

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_static_eligible_inventory_61 import pratt_word


def inv(ranks, positions):
    ranks = sorted(ranks)
    return sum(positions[a] > positions[b]
               for i, a in enumerate(ranks) for b in ranks[i + 1:])


def tree_lcas(lo, hi):
    """A fixed balanced ordered rank tree on the whole node band."""
    out = {}

    def walk(a, b):
        if b - a <= 1:
            return
        mid = (a + b) // 2
        for u in range(a, mid):
            for v in range(mid, b):
                out[u, v] = (a, b)
        walk(a, mid)
        walk(mid, b)

    walk(lo, hi)
    return out


def swap_positions(positions, event):
    a, b = event['a'], event['b']
    positions[a], positions[b] = positions[b], positions[a]


def check(h, totals):
    data = orbit(h)
    nodes = data['nodes']
    initial_positions = {r: p for p, r in data['input'].items()}
    bands = {n['id']: set(range(n['rank_lo'], n['rank_hi'])) for n in nodes}
    labels = {}
    lcas = {}
    for n in nodes:
        nid = n['id']
        labels[nid] = {n['rank_lo']: 0}
        for g, cid in n['children'].items():
            labels[nid].update({r: g for r in bands[cid]})
        assert set(labels[nid]) == bands[nid]
        lcas[nid] = tree_lcas(n['rank_lo'], n['rank_hi'])

    # Each entry accumulates the exact scalar telescope at a live node.
    ledgers = {n['id']: {'I': 0, 'D': 0, 'B': 0, 'cross': 0, 'internal': 0,
                        'pool': {n['rank_lo']}, 'terminal': 0}
               for n in nodes}
    local = Counter()
    for snap in data['snapshots']:
        q, before, after, events = (snap[k] for k in ('q', 'before', 'after', 'events'))

        # Independently check the endpoint matching and complete-pass semantics.
        at = {p: r for r, p in before.items()}
        input_pairs = {(u, u + q) for u, a in at.items()
                       if u + q in at and a > at[u + q]}
        assert input_pairs == {(e['u'], e['v']) for e in events}
        endpoints = [p for e in events for p in (e['u'], e['v'])]
        assert len(endpoints) == len(set(endpoints))
        sorted_pass = dict(before)
        chains = {}
        for p in at:
            chains.setdefault(p % q, []).append(p)
        for positions in chains.values():
            positions.sort()
            for p, r in zip(positions, sorted(at[p] for p in positions)):
                sorted_pass[r] = p
        assert sorted_pass == after
        local['passes'] += 1
        local['matching_swaps'] += len(events)

        active_pools = []
        for n in nodes:
            if q <= n['cut']:
                continue
            nid = n['id']
            band = bands[nid]
            old = {r for r in band if labels[nid][r] == 0 or labels[nid][r] > q}
            current = {r for r in band if labels[nid][r] == q}
            ledger = ledgers[nid]
            assert old == ledger['pool']
            active_pools.append((nid, old))
            green = [e for e in events if e['green'] and e['lca'] == nid]
            old_events = [e for e in events if e['a'] in old and e['b'] in old]
            assert all(e['a'] in current and e['b'] in old for e in green)
            assert {e['a'] for e in green} == current
            assert not any(e['green'] for e in old_events)

            # Exhaust the autonomous node's three commuting categories.
            for e in events:
                if e['a'] not in band and e['b'] not in band:
                    continue
                assert e['a'] in band and e['b'] in band
                if e in green or e in old_events:
                    continue
                ga, gb = labels[nid][e['a']], labels[nid][e['b']]
                assert ga == gb and 0 < ga < q
            assert all(after[r] == before[r] + q for r in current)
            assert inv(current, before) == inv(current, after)
            # Translation preserves every pair, hence every internal reserve.
            assert all((before[a] < before[b]) == (after[a] < after[b])
                       for a in current for b in current if a < b)

            green_state = dict(before)
            moved = {e['b'] for e in green}
            for e in green:
                swap_positions(green_state, e)
            assert all(green_state[b] == before[b] - q for b in moved)
            stationary = old - moved
            assert all(green_state[c] == before[c] for c in stationary)
            crossings = [(b, c) for b in moved for c in stationary
                         if before[b] - q < before[c] < before[b]]
            signed = sum(1 if b > c else -1 for b, c in crossings)
            injection = inv(old, green_state) - inv(old, before)
            assert injection == signed

            tree_signed = Counter()
            for b, c in crossings:
                tree_signed[lcas[nid][min(b, c), max(b, c)]] += 1 if b > c else -1
            tree_before = Counter()
            tree_after = Counter()
            for a in old:
                for b in old:
                    if a >= b:
                        continue
                    key = lcas[nid][a, b]
                    tree_before[key] += before[a] > before[b]
                    tree_after[key] += green_state[a] > green_state[b]
            assert all(tree_after[k] - tree_before[k] == tree_signed[k]
                       for k in set(tree_after) | set(tree_before) | set(tree_signed))
            assert sum(max(v, 0) for v in tree_signed.values()) <= sum(b > c for b, c in crossings)

            # Reorder the disjoint matching: all node Green gates first.
            state = dict(green_state)
            dissipation = 0
            for e in old_events:
                a, b = e['a'], e['b']
                u, v = state[a], state[b]
                assert (u, v) == (e['u'], e['v']) and a > b
                interior = sum(u < state[c] < v and b < c < a for c in old)
                previous = inv(old, state)
                swap_positions(state, e)
                drop = previous - inv(old, state)
                assert drop == 1 + 2 * interior
                dissipation += drop
                local['old_swaps'] += 1
                if q <= nodes[e['lca']]['cut']:
                    local['retired_old_swaps'] += 1
                else:
                    local['live_old_swaps'] += 1
            assert all(state[r] == after[r] for r in old)
            assert dissipation == inv(old, green_state) - inv(old, after)
            assert dissipation >= len(old_events)
            admission = inv(old | current, after) - inv(old, after)
            assert admission >= 0
            admitted_internal = inv(current, after)
            admitted_cross = admission - admitted_internal
            assert admitted_cross == sum(after[a] > after[b] for a in old for b in current)
            if current:
                child = n['children'][q]
                assert ledgers[child]['terminal'] == admitted_internal
            # Old support is a geometric birth mask; old-old permutations do
            # not change it.  Current support after birth is its residual T_q.
            old_support = {initial_positions[r] for r in old}
            current_support = {initial_positions[r] + q for r in current}
            assert {before[r] for r in old} == old_support
            assert {after[r] for r in current} == current_support
            old_after_support = (old_support - current_support) | {p - q for p in current_support}
            assert {after[r] for r in old} == old_after_support
            assert admitted_cross == sum(p_old > p_current
                                         for p_old in old_after_support for p_current in current_support)
            assert inv(old | current, after) == inv(old, before) + injection - dissipation + admission
            ledger['I'] += injection
            ledger['D'] += dissipation
            ledger['B'] += admission
            ledger['cross'] += admitted_cross
            ledger['internal'] += admitted_internal
            ledger['pool'] = old | current
            ledger['terminal'] = inv(old | current, after)
            local['active_node_passes'] += 1
            local['crossing_pairs'] += len(crossings)
            local['current_pair_checks'] += len(current) * (len(current) - 1) // 2
            local['negative_injection_passes'] += injection < 0
            local['positive_admissions'] += admission > 0

        # Live-node old pools form a disjoint family at this pass.
        union = set()
        for _, pool in active_pools:
            assert union.isdisjoint(pool)
            union.update(pool)
        for e in events:
            owners = [nid for nid, pool in active_pools if e['a'] in pool and e['b'] in pool]
            assert len(owners) == (0 if e['green'] else 1)
            if owners:
                owner = owners[0]
                ancestor = e['lca']
                while nodes[ancestor]['cut'] >= q:
                    ancestor = nodes[ancestor]['parent']
                    assert ancestor is not None
                assert ancestor == owner
                local['assigned_extras'] += 1

    for n in nodes:
        ledger = ledgers[n['id']]
        assert ledger['pool'] == bands[n['id']]
        assert ledger['D'] == ledger['I'] + ledger['B'] - ledger['terminal']
        local['node_telescopes'] += 1
    assert local['assigned_extras'] == local['old_swaps']
    assert local['old_swaps'] == len(data['swaps']) - data['certificate']
    assert sum(l['internal'] for l in ledgers.values()) == sum(ledgers[n['id']]['terminal'] for n in nodes[1:])
    assert sum(l['D'] for l in ledgers.values()) == sum(l['I'] + l['cross'] for l in ledgers.values()) - ledgers[0]['terminal']
    local['global_transfer_telescopes'] += 1
    totals.update(local)
    totals['orbits'] += 1
    return local, ledgers


def main():
    totals = Counter()
    cases = sorted(set(pratt_word(146)) - {1})
    for h in cases:
        local, ledgers = check(h, totals)
        if h == 64:
            assert local['assigned_extras'] == 6
            assert local['live_old_swaps'] == local['retired_old_swaps'] == 3
            root = ledgers[0]
            print('h=64 root ledger:', {k: root[k] for k in ('I', 'B', 'D', 'terminal')})
    assert totals['assigned_extras'] > 0
    assert totals['retired_old_swaps'] > 0 and totals['live_old_swaps'] > 0
    assert totals['positive_admissions'] > 0
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Exact identities and finite semantic checks only; no asymptotic cost claim.')


if __name__ == '__main__':
    main()
