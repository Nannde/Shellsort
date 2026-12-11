"""Exact recursive actual-swap counterexamples; no asymptotic rate claim."""

from verify_agent_pratt_primitive_affine_bands_61 import affine_band, least_power_above
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word


def witness(h, target):
    band = sorted(affine_band(h))
    M = max(band)
    _, _, H = birth(M + 1)
    greens = {}
    order, paths, cuts = [], [], []

    def rec(T, cutoff, offset, path):
        node = len(cuts)
        cuts.append(cutoff)
        order.append(offset)
        paths.append(path + [(node, 0)])
        groups = {}
        for t in T:
            if t:
                groups.setdefault(H[t], []).append(t)
        for q, group in sorted(groups.items(), reverse=True):
            assert q > cutoff
            greens.setdefault(q, set()).update(M - offset - t for t in group)
            rec([t - q for t in group], q, offset + q, path + [(node, q)])

    rec([M - u for u in band], h, 0, [])
    assert len(order) == h and len(set(order)) == h
    actual = {M - t: rank for rank, t in enumerate(order)}
    assert set(actual) == set(band)
    assert all(H[u] == h for u in band)
    extra = certificate = passes = 0
    found = None
    for q in pratt_word(M + 1):
        if q <= h:
            continue
        inverse = [u for u in band if u + q in actual and actual[u] > actual[u + q]]
        ends = [v for u in inverse for v in (u, u + q)]
        assert len(ends) == len(set(ends)), 'pass inversion set must be a matching'
        green = greens.get(q, set())
        assert green <= set(inverse), 'every scheduled Green gate is actually inverted'
        certificate += len(green)
        for u in inverse:
            v = u + q
            a, b = actual[u], actual[v]
            if u not in green:
                extra += 1
                if (q, u, v, a, b) == target:
                    assert found is None
                    for (node_a, child_a), (node_b, child_b) in zip(paths[a], paths[b]):
                        assert node_a == node_b
                        if child_a != child_b:
                            found = dict(h=h, M=M, q=q, u=u, v=v, a=a, b=b,
                                         lca=node_a, cutoff=cuts[node_a],
                                         child_a=child_a, child_b=child_b)
                            break
                    assert found is not None
                    nonzero = [g for g in (found['child_a'], found['child_b']) if g]
                    assert nonzero and q < min(nonzero)
                    assert u not in green
            actual[u], actual[v] = actual[v], actual[u]
        assert all(actual[u] < actual[u + q] for u in band if u + q in actual)
        passes += 1
    assert found is not None
    found.update(extra=extra, certificate=certificate, passes=passes)
    return found


def main():
    two = witness(1024, (2187, 2482, 4669, 251, 246))
    three = witness(19683, (65536, 123267, 188803, 285, 269))
    assert two['q'] >= 2 * two['h']
    assert three['q'] >= 3 * three['h']
    assert three['q'] == 2 * least_power_above(three['h'], 2)
    assert three['extra'] == 9882
    print('PASS: two exact long-gap actual nongreen counterexamples')
    print(two)
    print(three)
    print('Rejects q<2h, q<3h, and first-opposite-prime-connector support only.')
    print('No universal constant-gap restriction or asymptotic extra cost asserted.')


if __name__ == '__main__':
    main()
