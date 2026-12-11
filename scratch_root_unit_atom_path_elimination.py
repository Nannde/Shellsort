"""Pure checks of unit-atom contraction, no frozen artifacts overwritten."""
from itertools import permutations
from random import Random
from scratch_root_inverse_matching_2cnf import held, clauses, tilings


def path_polynomial(m, z):
    a, b = 1, 1+z
    for _ in range(m):
        a, b = b, b+z*a
    return a


def check(y, g, anchors):
    n, m = len(y), len(y)-g
    cs = clauses(y, g, anchors)
    units = {i for i in range(m) if y[i+g]-y[i] == 1}
    assert all(not positive or u not in units and v not in units
               for u, v, positive in cs)
    for u in units:
        x = list(y)
        x[u], x[u+g] = x[u+g], x[u]
        assert all(held(x, r) for r in anchors)
    parent = list(range(m+1))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for u, v, positive in cs:
        if positive:
            parent[find(u)] = find(m if v < 0 else v)
    components = {}
    for i in range(m):
        components.setdefault(find(i), set()).add(i)
    zero = find(m)
    forbidden = set()
    edges = set()
    for u, v, positive in cs:
        if positive:
            continue
        if u in units or v in units:
            i, j = (u, v) if u in units else (v, u)
            if abs(i-j) != g:
                assert y[j] < y[i] < y[i+g] < y[j+g], (y,g,anchors,i,j)
        a, b = find(u), find(v)
        if a == b:
            forbidden.add(a)
        else:
            edges.add(tuple(sorted((a, b))))
    blocked = forbidden | {zero}
    unit_roots = {find(u) for u in units}
    assert all(components[u] == {u} and u not in blocked for u in unit_roots)
    nonunits = [c for c in components if c not in unit_roots and c not in blocked]
    unit_edges = {e for e in edges if set(e) <= unit_roots}
    assert unit_edges == {tuple(sorted((u,u+g))) for u in units if u+g in units}
    partition = [0, 0]
    for mask in range(1 << len(nonunits)):
        selected = {c for j,c in enumerate(nonunits) if mask >> j & 1}
        if any(a in selected and b in selected for a,b in edges):
            continue
        mass = sum(len(components[c]) for c in selected)
        available = unit_roots - {u for u in unit_roots
                                 if any((a == u and b in selected) or
                                        (b == u and a in selected) for a,b in edges)}
        adjacency = {u: set() for u in available}
        for a,b in unit_edges:
            if a in available and b in available:
                adjacency[a].add(b)
                adjacency[b].add(a)
        lengths, visited = [], set()
        for u in available:
            if u in visited:
                continue
            pending, count, edge_twice = [u], 0, 0
            while pending:
                a = pending.pop()
                if a in visited:
                    continue
                visited.add(a)
                count += 1
                edge_twice += len(adjacency[a])
                assert len(adjacency[a]) <= 2
                pending.extend(adjacency[a]-visited)
            assert edge_twice == 2*(count-1)
            lengths.append(count)
        for zz,z in enumerate((1,2)):
            term = z**mass
            for length in lengths:
                term *= path_polynomial(length,z)
            partition[zz] += term
    literal = [0,0]
    for bb in tilings(n,g):
        x = list(y)
        for i in bb:
            x[i], x[i+g] = y[i+g], y[i]
        if all(held(x,r) for r in anchors):
            literal[0] += 1
            literal[1] += 2**len(bb)
    assert partition == literal, (y,g,anchors,partition,literal)
    return len(units), partition


if __name__ == '__main__':
    rng = Random(181019)
    cases = unit_atoms = 0
    for n in range(2,7):
        for y in permutations(range(n)):
            for g in range(1,n):
                if not held(y,g):
                    continue
                anchors = [r for r in range(1,n) if r != g and held(y,r)]
                unit, _ = check(y,g,anchors)
                cases += 1
                unit_atoms += unit
    for _ in range(1000):
        n = rng.randrange(7,14)
        g = rng.randrange(max(1,n//3),n)
        y = list(range(n))
        rng.shuffle(y)
        for r in range(g):
            y[r::g] = sorted(y[r::g])
        anchors = [r for r in range(1,n) if r != g and held(y,r)]
        anchors = [r for r in anchors if rng.randrange(2)]
        unit, _ = check(y,g,anchors)
        cases += 1
        unit_atoms += unit
    for m in range(101):
        value = path_polynomial(m,2)
        assert 3*value == 2**(m+2)-(-1)**m
        assert 2**m <= value
        assert 2*value <= 3*2**m
    print(dict(status='PASS', fibers=cases, unit_atoms=unit_atoms,
               partition_values=(1,2), path_lengths_checked=101))
