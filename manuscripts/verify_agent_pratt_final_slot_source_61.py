"""Final full-root slot inversion source with chronological component credit."""

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_static_eligible_inventory_61 import pratt_word
from verify_agent_pratt_terminal_component_stock_61 import (
    activation_component_stock, green_wire_graph,
)


def inversions(values):
    bit = [0] * (len(values) + 1)
    count = 0
    for seen, value in enumerate(values):
        k, prefix = value + 1, 0
        while k:
            prefix += bit[k]
            k -= k & -k
        count += seen - prefix
        k = value + 1
        while k < len(bit):
            bit[k] += 1
            k += k & -k
    return count


def check(h):
    data = orbit(h)
    phases, final_slot = green_wire_graph(data)
    terminal_order = sorted(final_slot, key=final_slot.get)
    index = {w: k for k, w in enumerate(terminal_order)}
    z = list(terminal_order)  # Initial moving ranks y_w=w, in final-slot order.
    K0 = inversions(z)
    parent, lo, hi = list(range(h)), list(range(h)), list(range(h))
    M = max(data['input'])
    initial_slot = {w: p for p, w in data['input'].items()}
    future_positive = {w: M-initial_slot[w] for w in range(h)}
    future_left = {w: M-final_slot[w] for w in range(h)}
    wire_before = dict(data['input'])

    def find(w):
        while parent[w] != w:
            parent[w] = parent[parent[w]]
            w = parent[w]
        return w

    Rf = possible_backwards = forward = backwards = plus = minus = gates = 0
    J = K0
    for q, phase in phases.items():
        snap = next(s for s in data['snapshots'] if s['q'] == q)
        for e in snap['events']:
            if e['green']:
                i, j = wire_before[e['u']], wire_before[e['v']]
                future_positive[i] -= q
                future_left[j] -= q
        current_slot = {w: p for p, w in phase['wire'].items()}
        for w in range(h):
            assert future_positive[w] >= 0 and future_left[w] >= 0
            assert final_slot[w] == current_slot[w] + future_positive[w] - future_left[w]
        for i, j in phase['edges']:
            assert current_slot[j] - current_slot[i] == q
            assert future_positive[i] == future_positive[j]
            assert final_slot[i] - final_slot[j] == future_left[j] - future_left[i] - q
            assert (final_slot[i] > final_slot[j]) == (future_left[j] - future_left[i] > q)
            A, B = find(i), find(j)
            k, ell = index[i], index[j]
            a, b = z[k], z[ell]
            assert find(a) == A and find(b) == B
            possible = hi[A] > lo[B]
            if possible and k > ell:
                m = min(k - ell, hi[A] - lo[B])
                assert m >= 1
                Rf += m
                possible_backwards += 1
            if a > b:
                assert possible
                middle = sum(b < c < a for c in z[min(k, ell)+1:max(k, ell)])
                amount = 1 + 2 * middle
                if k < ell:
                    forward += 1
                    minus += amount
                    J -= amount
                else:
                    assert amount <= 2 * min(k-ell, a-b) - 1 <= 2*m - 1
                    backwards += 1
                    plus += amount
                    J += amount
                z[k], z[ell] = z[ell], z[k]
            elif not possible:
                assert a < b
            if A != B and possible:
                parent[B] = A
                lo[A], hi[A] = min(lo[A], lo[B]), max(hi[A], hi[B])
            gates += 1
        assert J == inversions(z)
        expected = {r: p for r, p in next(s for s in data['snapshots'] if s['q'] == q)['after'].items()}
        for p, w in phase['wire'].items():
            assert expected[z[index[w]]] == p
            assert find(z[index[w]]) == find(w)
        wire_before = phase['wire']
    assert all(v == 0 for v in future_positive.values())
    assert all(v == 0 for v in future_left.values())
    components = {}
    for w in range(h):
        components.setdefault(find(w), []).append(w)
    zmin = [None] * h
    for comp in components.values():
        for k, rank in zip(sorted(index[w] for w in comp), sorted(comp)):
            zmin[k] = rank
    Kact = inversions(zmin)
    actual_final = data['snapshots'][-1]['after']
    physical_order = sorted(actual_final, key=actual_final.get)
    V = inversions(physical_order)
    E = sum(not e['green'] for e in data['swaps'])
    assert V == J == K0 + plus - minus
    assert E == forward + backwards <= minus + backwards
    assert Kact <= V and Kact <= K0
    assert E <= K0 - V + 2*Rf <= K0 - Kact + 2*Rf
    anchor = activation_component_stock(data, phases, final_slot)
    assert anchor['K'] == Kact
    assert anchor['shadow_stock'] == K0
    assert anchor['components'] == len(components)
    return dict(h=h, C=data['certificate'], E=E, K0=K0, Kact=Kact,
                Rf=Rf, possible_backwards=possible_backwards,
                actual_backwards=backwards, upper=K0-Kact+2*Rf,
                anchor_upper=anchor['source'], components=len(components),
                terminal=V, gates=gates)


def main():
    cases = gates = 0
    for h in pratt_word(146):
        if h == 1:
            continue
        result = check(h)
        cases += 1
        gates += result['gates']
    small = check(64)
    large = check(1024)
    assert small['Rf'] == 0 and small['upper'] == 10
    assert large['Rf'] == 38 and large['possible_backwards'] == 2
    assert large['actual_backwards'] == 2
    assert large['upper'] == 1732 and large['anchor_upper'] == 2524
    print(f'PASS: {cases} complete recursive inputs, {gates} final-slot gate audits')
    for result in (small, check(243), check(729), large):
        print(result)
    print('Full-root final-slot coordinates; no asymptotic Rf or uptake bound.')


if __name__ == '__main__':
    main()
