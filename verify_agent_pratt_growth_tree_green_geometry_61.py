"""Exact Green-only geometry via chronological growth-tree postorder cycles."""

from collections import Counter

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word


def postorder_cycle(T, H):
    T = set(T)
    children = {t: [] for t in T}
    for t in T - {0}:
        p = t - H[t]
        assert p in T and 0 <= p < t
        if p:
            assert H[p] > H[t]
        children[p].append(t)
    for p in T:
        children[p].sort(key=lambda t: H[t], reverse=True)
        assert len({H[t] for t in children[p]}) == len(children[p])

    def post(t):
        word = []
        for child in children[t]:
            word.extend(post(child))
        return word + [t]

    cyclic = [0]
    for child in children[0]:
        cyclic.extend(post(child))
    assert len(cyclic) == len(T) and set(cyclic) == T
    phi = {a: b for a, b in zip(cyclic, cyclic[1:] + cyclic[:1])}
    return phi, cyclic


def check(h, totals):
    data = orbit(h)
    M = max(data['input'])
    _, _, H = birth(M + 1)
    result = {}
    for node in reversed(data['nodes']):
        T = set(node['T'])
        phi, cyclic = postorder_cycle(T, H)
        # Independently compose only THIS node's chronological Green gates.
        token_at = {t: t for t in T}
        for g in sorted({H[t] for t in T - {0}}, reverse=True):
            targets = [t for t in T if H[t] == g]
            touched = [u for t in targets for u in (t, t - g)]
            assert len(touched) == len(set(touched))
            for t in targets:
                token_at[t], token_at[t - g] = token_at[t - g], token_at[t]
        actual_phi = {r: t for t, r in token_at.items()}
        assert phi == actual_phi
        final = {node['rank_lo']: phi[0]}
        for g, cid in node['children'].items():
            for rank, local in result[cid].items():
                final[rank] = phi[g + local]
        assert set(final.values()) == T
        result[node['id']] = final
        totals['node_cycles'] += 1
        totals['cycle_tokens'] += len(T)

    # Compose the GLOBAL face circuit in its original chronological order.
    token_at = dict(data['input'])
    face_initial = {}
    for r, p in ((r, p) for p, r in data['input'].items()):
        t = M - p
        word = []
        while t:
            g = H[t]
            word.append(g)
            t -= g
        assert word == sorted(set(word))
        face_initial[r] = set(word)
    faces = {frozenset(F) for F in face_initial.values()}
    assert len(faces) == h
    for F in faces:
        for g in F:
            assert F - {g} in faces
    left, right = {r: set() for r in range(h)}, {r: set() for r in range(h)}
    for q in pratt_word(M + 1):
        if q <= h:
            continue
        geometric = set()
        for node in data['nodes']:
            if q > node['cut']:
                geometric.update(M - node['off'] - t for t in node['T'] if t and H[t] == q)
        coordinate = {M - sum(F) for F in faces if q in F}
        assert geometric == coordinate
        for u in geometric:
            a, b = token_at[u], token_at[u + q]
            right[a].add(q)
            left[b].add(q)
            token_at[u], token_at[u + q] = b, a
        totals['face_matching_checks'] += 1
    final_positions = {r: p for p, r in token_at.items()}
    assert final_positions == {r: M - off for r, off in result[0].items()}
    for r, p in final_positions.items():
        final_face = next(F for F in faces if sum(F) == M - p)
        assert right[r] == face_initial[r]
        assert left[r] == set(final_face)
        assert left[r].isdisjoint(right[r])
        totals['face_wire_checks'] += 1
    assert sum(len(F) for F in left.values()) == data['certificate']
    assert sum(sum(F) for F in left.values()) == data['weighted_certificate']
    totals['orbits'] += 1
    return data, H


def main():
    totals = Counter()
    for h in sorted(set(pratt_word(146)) - {1}) + [243, 512, 729, 1024]:
        check(h, totals)
    # Birth intervals of the original recursive rank tree are not subtrees
    # of the chronological predecessor tree.  This defeats that shortcut.
    data, H = check(4, Counter())
    T = set(data['nodes'][0]['T'])
    ancestors = {}
    for t in T:
        path = [t]
        while t:
            t -= H[t]
            path.append(t)
        ancestors[path[0]] = path
    witness = None
    for g in data['nodes'][0]['children']:
        group = {t for t in T if t and H[t] == g}
        common = set.intersection(*(set(ancestors[t]) for t in group))
        lca = max(common)
        subtree = {t for t in T if lca in ancestors[t]}
        if group != subtree:
            witness = g, sorted(group), lca, sorted(subtree)
            break
    assert witness is not None
    print('h=4 birth-group/growth-subtree counter:', witness)
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Exact final Green geometry and canonical face agreement; no stock-tail estimate.')


if __name__ == '__main__':
    main()
