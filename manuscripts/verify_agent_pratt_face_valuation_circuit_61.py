"""Canonical divisibility antichains and primitive circuit valuation extraction."""

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph


def valuation(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def canonical(t, H):
    coins = []
    while t:
        q = H[t]
        coins.append(q)
        t -= q
    return frozenset(coins)


def check(h):
    data = orbit(h)
    M = max(data['input'])
    _, _, H = birth(M+1)
    faces = {M-p: canonical(M-p, H) for p in data['input']}
    antichain_pairs = 0
    for F in faces.values():
        assert len({valuation(g, 2) for g in F}) == len(F)
        assert len({valuation(g, 3) for g in F}) == len(F)
        ordered = sorted(F, key=lambda g: valuation(g, 2))
        assert all(valuation(a, 3) > valuation(b, 3)
                   for a, b in zip(ordered, ordered[1:]))
        for g in F:
            for G in F:
                if g < G:
                    assert G % g != 0
                    antichain_pairs += 1
    phases, final_slot = green_wire_graph(data)
    circuits = binary_pairs = binary_singletons = ternary_pairs = 0
    backward = 0
    for q, phase in phases.items():
        positions = {w: p for p, w in phase['wire'].items()}
        for i, j in phase['edges']:
            large_i = frozenset(g for g in faces[M-positions[i]] if g > q)
            large_j = frozenset(g for g in faces[M-positions[j]] if g > q)
            assert sum(large_i)-sum(large_j) == q
            U, V = large_i-large_j, large_j-large_i
            assert U and U.isdisjoint(V)
            r = min(valuation(g, 2) for g in U | V)
            a = valuation(q, 2)
            assert r <= a
            L = [g for g in U if valuation(g, 2) == r]
            R = [g for g in V if valuation(g, 2) == r]
            assert len(L) <= 1 and len(R) <= 1
            if r < a:
                assert len(L) == len(R) == 1
                x, y = L[0], R[0]
                d = abs(valuation(x, 3)-valuation(y, 3))
                assert d >= 1
                lift = 1 if d % 2 else 2 + valuation(d, 2)
                assert valuation(abs(x-y), 2) == r+lift
                binary_pairs += 1
            else:
                assert len(L)+len(R) == 1
                binary_singletons += 1
            s = min(valuation(g, 3) for g in U | V)
            b = valuation(q, 3)
            assert s <= b
            L = [g for g in U if valuation(g, 3) == s]
            R = [g for g in V if valuation(g, 3) == s]
            assert len(L) <= 1 and len(R) <= 1
            if s < b:
                assert len(L) == len(R) == 1
                x, y = L[0], R[0]
                d = abs(valuation(x, 2)-valuation(y, 2))
                assert d >= 2 and d % 2 == 0
                assert valuation(abs(x-y), 3) == s+1+valuation(d, 3)
                ternary_pairs += 1
            else:
                assert L or R
                assert (sum(L)-sum(R)) // (3**s) % 3 == q // (3**b) % 3
            if final_slot[i] > final_slot[j]:
                small_i = frozenset(g for g in faces[M-final_slot[i]] if g < q)
                small_j = frozenset(g for g in faces[M-final_slot[j]] if g < q)
                assert sum(small_j)-sum(small_i) > q
                assert small_j-small_i
                backward += 1
            circuits += 1
    return dict(h=h, C=data['certificate'], antichain_pairs=antichain_pairs,
                circuits=circuits, binary_pairs=binary_pairs,
                binary_singletons=binary_singletons, ternary_pairs=ternary_pairs,
                backward_gates=backward)


def main():
    cases = circuits = pairs = 0
    for h in pratt_word(146):
        if h == 1:
            continue
        result = check(h)
        cases += 1
        circuits += result['circuits']
        pairs += result['antichain_pairs']
    print(f'PASS: {cases} canonical complexes, {pairs} antichain pairs, '
          f'{circuits} primitive circuit extractions')
    for h in (64, 243, 729, 1024):
        print(check(h))
    print('Unique lowest-valuation witnesses per circuit; no global reuse bound.')


if __name__ == '__main__':
    main()
