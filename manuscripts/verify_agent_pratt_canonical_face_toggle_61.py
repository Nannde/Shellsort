"""Canonical face complex, full Green coordinate toggles, and discrete stock."""

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph


def check(h):
    data = orbit(h)
    physical = sorted(data['input'])
    M = max(physical)
    W = {M-p for p in physical}
    _, _, H = birth(M+1)
    word = {}
    for t in W:
        remaining, coins = t, []
        while remaining:
            q = H[remaining]
            assert q > h and (not coins or q > coins[-1])
            coins.append(q)
            remaining -= q
        word[t] = frozenset(coins)
    faces = set(word.values())
    assert len(faces) == h
    by_face = {F: t for t, F in word.items()}
    ground = sorted(q for F in faces for q in F)
    ground = sorted(set(ground))
    assert set(ground) == {q for q in pratt_word(M+1) if q > h and q in W}
    deletion_checks = 0
    for F in faces:
        assert sum(F) == by_face[F]
        for q in F:
            assert F-{q} in faces
            assert word[by_face[F]-q] == F-{q}
            deletion_checks += 1
    assert deletion_checks == data['certificate']
    initial = {r: word[M-p] for p, r in data['input'].items()}
    lexfaces = sorted(faces, key=lambda F: tuple(q in F for q in ground))
    assert [initial[r] for r in range(h)] == lexfaces
    current = dict(initial)
    wire = dict(data['input'])
    positive = [0]*h
    left = [0]*h
    positive_weight = [0]*h
    left_weight = [0]*h
    geometric_edges = toggles = 0
    for q in pratt_word(M+1):
        if q <= h:
            continue
        explicit = set()
        for n in data['nodes']:
            if q > n['cut']:
                explicit.update(M-n['off']-t for t in n['T'] if t and H[t] == q)
        coordinate = {M-by_face[F] for F in faces if q in F}
        assert explicit == coordinate
        endpoints = [p for u in explicit for p in (u, u+q)]
        assert len(endpoints) == len(set(endpoints))
        before = dict(current)
        for r, F in before.items():
            if q in F:
                assert q in initial[r]
                current[r] = F-{q}
                positive[r] += 1
                positive_weight[r] += q
                toggles += 1
            elif F|{q} in faces:
                assert q not in initial[r]
                current[r] = F|{q}
                left[r] += 1
                left_weight[r] += q
                toggles += 1
        for u in explicit:
            wire[u], wire[u+q] = wire[u+q], wire[u]
            geometric_edges += 1
        assert set(current.values()) == faces
        for p, r in wire.items():
            assert current[r] == word[M-p]
    final = current
    final_slot = {r: p for p, r in wire.items()}
    for r in range(h):
        assert initial[r].isdisjoint(final[r])
        assert positive[r] == len(initial[r])
        assert left[r] == len(final[r])
        assert positive_weight[r] == sum(initial[r])
        assert left_weight[r] == sum(final[r]) == M-final_slot[r]
    assert geometric_edges == sum(left) == sum(positive) == data['certificate']
    assert sum(left_weight) == sum(positive_weight) == data['weighted_certificate']
    phases, f = green_wire_graph(data)
    assert f == final_slot
    circuits = 0
    for q, phase in phases.items():
        for i, j in phase['edges']:
            Fi, Fj = word[M-next(p for p, w in phase['wire'].items() if w == i)], word[M-next(p for p, w in phase['wire'].items() if w == j)]
            assert q not in Fi and q not in Fj
            prefix_i = frozenset(g for g in initial[i] if g < q)
            prefix_j = frozenset(g for g in initial[j] if g < q)
            assert prefix_i == prefix_j
            large_i = frozenset(g for g in final[i] if g > q)
            large_j = frozenset(g for g in final[j] if g > q)
            small_i = frozenset(g for g in final[i] if g < q)
            small_j = frozenset(g for g in final[j] if g < q)
            assert Fi == prefix_i | large_i and Fj == prefix_j | large_j
            assert sum(large_i)-sum(large_j) == q
            assert (f[i] > f[j]) == (sum(small_j)-sum(small_i) > q)
            circuits += 1
    return dict(h=h, faces=len(faces), ground=len(ground), C=data['certificate'],
                deletion_checks=deletion_checks, toggles=toggles,
                geometric_edges=geometric_edges, additive_circuits=circuits)


def main():
    cases = deletions = edges = circuits = 0
    for h in pratt_word(146):
        if h == 1:
            continue
        result = check(h)
        cases += 1
        deletions += result['deletion_checks']
        edges += result['geometric_edges']
        circuits += result['additive_circuits']
    print(f'PASS: {cases} complexes, {deletions} canonical deletions, '
          f'{edges} full Green edges, {circuits} additive circuits')
    for h in (64, 243, 1024):
        print(check(h))
    print('Discrete C_h left-step stock; circuit reuse remains unbounded here.')


if __name__ == '__main__':
    main()
