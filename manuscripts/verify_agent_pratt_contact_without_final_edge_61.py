"""A true component stock loss with no final Pratt edge between supports."""

from collections import Counter

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_component_contact_stock_61 import components, cross_inv
from verify_agent_pratt_destroyable_rank_holes_61 import sort_component
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph


def smooth(n):
    if n <= 0:
        return False
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n == 1


def face(t, H):
    word = []
    while t:
        word.append(H[t])
        t -= H[t]
    assert word == sorted(set(word))
    return word


def first_witness(h):
    data = orbit(h)
    parts, f, _ = components(data, Counter())
    z = dict(f)
    for A in parts:
        sort_component(z, A)
    for i, A in enumerate(parts):
        for B in parts[i + 1:]:
            delta = cross_inv(A, B, f) - cross_inv(A, B, z)
            if delta and not any(smooth(abs(f[a] - f[b])) for a in A for b in B):
                return data, A, B, f, z, delta
    return None


def main():
    for h in sorted(set(pratt_word(82)) - {1, 81}):
        assert first_witness(h) is None
    data, A, B, f, z, delta = first_witness(81)
    assert A == {4, 30} and B == {7, 8, 9, 12}
    assert delta == 2
    assert {f[a] for a in A} == {337, 433}
    assert {f[b] for b in B} == {189, 285, 317, 413}
    differences = {abs(f[a] - f[b]) for a in A for b in B}
    assert differences == {20, 52, 76, 116, 148, 244}
    assert not any(smooth(g) for g in differences)
    changed = []
    for a in A:
        for b in B:
            before = (a < b) != (f[a] < f[b])
            after = (a < b) != (z[a] < z[b])
            if before != after:
                changed.append((a, b, int(before) - int(after)))
    assert sorted(changed) == [(4, 12, 1), (30, 7, 1)]
    assert cross_inv(A, B, f) == 5 and cross_inv(A, B, z) == 3

    # Reconstruct chronological component causality, not just hull overlap.
    phases, _ = green_wire_graph(data)
    parent = list(range(81))
    groups = {r: {r} for r in parent}
    state = dict(f)

    def find(r):
        while parent[r] != r:
            parent[r] = parent[parent[r]]
            r = parent[r]
        return r

    histories = {'A': [], 'B': []}
    for q, phase in phases.items():
        for i, j in phase['edges']:
            a, b = find(i), find(j)
            if a == b or max(groups[a]) <= min(groups[b]):
                continue
            union = groups[a] | groups[b]
            label = 'A' if union <= A else 'B' if union <= B else None
            if label:
                histories[label].append((q, i, j))
            if union == A:
                assert q == 96 and state[12] == 413
                assert f[12] == 317  # Earlier B minimum-routing moved it.
                previous = cross_inv(A, B, state)
                sort_component(state, union)
                assert previous - cross_inv(A, B, state) == 2
            else:
                sort_component(state, union)
            parent[b] = a
            groups[a] = union
            del groups[b]
    assert histories == {'A': [(96, 30, 4)],
                         'B': [(128, 8, 7), (96, 9, 8), (96, 12, 7)]}
    assert state == z
    for q, i, j in histories['A'] + histories['B']:
        snap = next(s for s in data['snapshots'] if s['q'] == q)
        wire = phases[q]['wire']
        assert any(not e['green'] and (wire[e['u']], wire[e['v']]) == (i, j)
                   for e in snap['events'])
        assert f[i] < f[j] and f[j] - f[i] == q

    M = max(data['input'])
    _, _, H = birth(M + 1)
    records = [(r, [g for _, g in data['paths'][r] if g], face(M - f[r], H), f[r], z[r])
               for r in sorted(A | B)]
    initial_faces = {r: set(g for _, g in data['paths'][r] if g) for r in A | B}
    final_faces = {r: set(face(M - f[r], H)) for r in A | B}
    assert min(initial_faces[4] ^ initial_faces[12]) == 216
    assert max(final_faces[4] ^ final_faces[12]) == 384
    assert min(initial_faces[30] ^ initial_faces[7]) == 128
    assert max(final_faces[30] ^ final_faces[7]) == 512
    # A cross pair's span need not be a single coin even inside one component.
    assert f[0] - f[2] == 224 and not smooth(224)
    print('h=81 true cross-component loss:', delta)
    print('cross inventory before/after:', cross_inv(A, B, f), cross_inv(A, B, z))
    print('nonsmooth cross-support differences:', sorted(differences))
    print('chronological seed circuits:', histories)
    print('rank / initial face / final face / Green slot / component-min slot:', records)
    print('PASS: exact minimal full-band witness among smooth h<=81; no final eligible cross-edge.')
    print('No super-C infinite-family assertion or actual-move asymptotic inference.')


if __name__ == '__main__':
    main()
