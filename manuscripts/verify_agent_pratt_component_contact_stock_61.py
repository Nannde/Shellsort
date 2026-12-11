"""Joint rank/support rectangle budget and median-dispersion identities."""

from collections import Counter
from bisect import bisect_left

from diagnose_agent_pratt_recursive_old_pool_61 import orbit
from verify_agent_pratt_destroyable_rank_holes_61 import inv, internal_inv, hole_weight, sort_component
from verify_agent_pratt_terminal_component_stock_61 import green_wire_graph
from verify_agent_pratt_static_eligible_inventory_61 import pratt_word


def dispersion(A):
    ranks = sorted(A)
    median = ranks[(len(ranks) - 1) // 2]
    return sum(abs(a - median) for a in ranks), median


def components(data, totals):
    phases, f = green_wire_graph(data)
    parent = list(range(data['h']))
    members = {r: {r} for r in parent}

    def find(r):
        while parent[r] != r:
            parent[r] = parent[parent[r]]
            r = parent[r]
        return r

    bridge_sum = uptake_sum = 0
    for phase in phases.values():
        for i, j in phase['edges']:
            a, b = find(i), find(j)
            if a == b or max(members[a]) <= min(members[b]):
                continue
            A, B = members[a], members[b]
            phiA, medA = dispersion(A)
            phiB, medB = dispersion(B)
            union = A | B
            phi, _ = dispersion(union)
            uptake = phi - phiA - phiB
            bridge = min(len(A), len(B)) * abs(medA - medB)
            assert 0 <= uptake <= bridge
            # Intersecting complete median intervals imply zero uptake.
            ra, rb = sorted(A), sorted(B)
            interval_a = (ra[(len(A) - 1) // 2], ra[len(A) // 2])
            interval_b = (rb[(len(B) - 1) // 2], rb[len(B) // 2])
            if max(interval_a[0], interval_b[0]) <= min(interval_a[1], interval_b[1]):
                assert uptake == 0
            uptake_sum += uptake
            bridge_sum += bridge
            parent[b] = a
            members[a] = union
            del members[b]
            totals['median_merge_audits'] += 1
    parts = sorted(members.values(), key=min)
    assert uptake_sum == sum(dispersion(A)[0] for A in parts)
    return parts, f, bridge_sum


def cross_inv(A, B, state):
    return sum((a < b) != (state[a] < state[b]) for a in A for b in B)


def check(h, totals):
    data = orbit(h)
    parts, f, bridge_sum = components(data, totals)
    z = dict(f)
    for A in parts:
        sort_component(z, A)
    loss = inv(f) - inv(z)
    internal = sum(internal_inv(A, f) for A in parts)
    bounds = [(min(A), max(A), min(f[a] for a in A), max(f[a] for a in A)) for A in parts]
    pair_loss = contact_budget = joint_hole_budget = contacts = positive = 0
    neighbor_mass = [0] * len(parts)
    for i, A in enumerate(parts):
        for j in range(i + 1, len(parts)):
            B = parts[j]
            rlo, rhi, plo, phi = bounds[i]
            slo, shi, qlo, qhi = bounds[j]
            contact = max(rlo, slo) <= min(rhi, shi) and max(plo, qlo) <= min(phi, qhi)
            drop = cross_inv(A, B, f) - cross_inv(A, B, z)
            assert 0 <= drop <= len(A) * len(B)
            if not contact:
                assert drop == 0
            if drop:
                assert contact
            pair_loss += drop
            positive += drop > 0
            if contact:
                contacts += 1
                contact_budget += len(A) * len(B)
                sa, sb = sorted(A), sorted(B)
                qAB = 2 * (sum(min(bisect_left(sa, b), len(A) - bisect_left(sa, b)) for b in B)
                           + sum(min(bisect_left(sb, a), len(B) - bisect_left(sb, a)) for a in A))
                assert drop <= qAB
                joint_hole_budget += min(len(A) * len(B), qAB)
                neighbor_mass[i] += len(B)
                neighbor_mass[j] += len(A)
            totals['component_pair_audits'] += 1
    assert loss == internal + pair_loss <= internal + contact_budget
    assert pair_loss <= joint_hole_budget <= sum(hole_weight(A) for A in parts)
    exposure_budget = sum(len(A) * (len(A) - 1 + neighbor_mass[i]) for i, A in enumerate(parts)) // 2
    assert loss <= exposure_budget
    assert exposure_budget == sum(len(A) * (len(A) - 1) // 2 for A in parts) + contact_budget
    phi = sum(dispersion(A)[0] for A in parts)
    correction = sum(len(A) // 2 for A in parts)
    assert loss <= 2 * phi - correction <= 2 * bridge_sum
    for A in parts:
        m = len(A)
        assert hole_weight(A) == 2 * (dispersion(A)[0] - m * m // 4)
    totals['orbits'] += 1
    totals['rectangle_contacts'] += contacts
    totals['positive_pair_losses'] += positive
    return {'h': h, 'loss': loss, 'internal': internal, 'cross_component_loss': pair_loss,
            'rectangle_contact_budget': contact_budget, 'contacts': contacts,
            'joint_rank_hole_contact_budget': joint_hole_budget,
            'positive_pair_losses': positive, 'median_dispersion': phi,
            'median_bound': 2 * phi - correction, 'median_bridge_budget': 2 * bridge_sum,
            'max_exposure': max(len(A) - 1 + neighbor_mass[i] for i, A in enumerate(parts))}


def main():
    totals = Counter()
    for h in sorted(set(pratt_word(146)) - {1}):
        result = check(h, totals)
        if h in (64, 81, 128):
            print(result)
    for h in (243, 512, 729, 1024):
        print(check(h, totals))
    print('PASS:', ', '.join(f'{k}={v}' for k, v in sorted(totals.items())))
    print('Joint-contact and median structural criteria only; no universal tail estimate.')


if __name__ == '__main__':
    main()
