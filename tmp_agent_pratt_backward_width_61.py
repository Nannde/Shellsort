"""Exact actual counter to terminal-forward extras for pure powers of three."""

from verify_agent_pratt_primitive_affine_bands_61 import affine_band
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word


def check():
    h = 3**10
    physical = sorted(affine_band(h))
    M = max(physical)
    _, _, H = birth(M+1)
    order, greens = [], {}

    def rec(T, cutoff, offset):
        order.append(offset)
        groups = {}
        for t in T:
            if t:
                groups.setdefault(H[t], []).append(t)
        for q, group in sorted(groups.items(), reverse=True):
            assert q > cutoff
            greens.setdefault(q, set()).update(M-offset-t for t in group)
            rec([t-q for t in group], q, offset+q)

    rec([M-p for p in physical], h, 0)
    x = {M-t: r for r, t in enumerate(order)}
    wire = dict(x)
    target = None
    extra_edges = []
    for q in pratt_word(M+1):
        if q <= h:
            continue
        inverted = [u for u in physical if u+q in x and x[u] > x[u+q]]
        endpoints = [p for u in inverted for p in (u, u+q)]
        assert len(endpoints) == len(set(endpoints))
        green = greens.get(q, set())
        assert green <= set(inverted)
        for u in green:
            v = u+q
            x[u], x[v] = x[v], x[u]
            wire[u], wire[v] = wire[v], wire[u]
        for u in physical:
            v = u+q
            if u in green or v not in x or x[u] < x[v]:
                continue
            a, b, i, j = x[u], x[v], wire[u], wire[v]
            event = dict(q=q, u=u, v=v, a=a, b=b, i=i, j=j)
            extra_edges.append(event)
            if (q, i, j, a, b) == (131072, 14799, 14798, 14799, 14798):
                assert target is None
                target = event
            x[u], x[v] = x[v], x[u]
        assert all(x[u] < x[u+q] for u in physical if u+q in x)
    f = {w: p for p, w in wire.items()}
    assert target is not None and target['a'] > target['b']
    assert f[target['i']] > f[target['j']]
    backwards = sum(f[e['i']] > f[e['j']] for e in extra_edges)
    assert backwards == 51 and len(extra_edges) == 35433
    target.update(h=h, M=M, final_i=f[target['i']], final_j=f[target['j']],
                  actual_backwards=backwards, extras=len(extra_edges), max_reverse_width=max((f[e['i']]-f[e['j']] for e in extra_edges),default=0), long_reverse=[e for e in extra_edges if f[e['i']]-f[e['j']]>=h][:3])
    return target


if __name__ == '__main__':
    print('PASS: pure-three actual terminal-backward counterexample')
    print(check())
    print('Rejects universal terminal-forwardness; no source rate inferred.')
