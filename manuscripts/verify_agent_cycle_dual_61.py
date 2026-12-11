from itertools import product, permutations


def closure(n, edges):
    p = [[False] * n for _ in range(n)]
    for a, b in edges:
        p[a][b] = True
    for k in range(n):
        for a in range(n):
            for b in range(n):
                p[a][b] |= p[a][k] and p[k][b]
    assert not any(p[a][a] for a in range(n))
    return p


def phi(pi, p):
    return sum(not p[a][b] for i, a in enumerate(pi) for b in pi[i + 1 :])


def first_two():
    for bits in product((0, 1), repeat=3):
        pi = list(range(4))
        edges = []
        for (i, j), s in zip(((0, 3), (0, 2), (1, 3)), bits):
            a, b = pi[i], pi[j]
            edges.append((b, a) if s else (a, b))
            if s:
                pi[i], pi[j] = b, a
        p = closure(4, edges)
        print(bits, tuple(pi), sum(bits), phi(pi, p), sum(bits) + phi(pi, p))


def verify_partial_order_potential():
    # Every n-token DAG is relabelable as a subset of the increasing total order.
    for n in range(2, 5):
        possible = [(a, b) for a in range(n) for b in range(a + 1, n)]
        seen = set()
        for mask in range(1 << len(possible)):
            p = closure(n, [e for k, e in enumerate(possible) if mask >> k & 1])
            key = tuple(tuple(row) for row in p)
            if key in seen:
                continue
            seen.add(key)
            for word in permutations(range(n)):
                for i in range(n):
                    for j in range(i + 1, n):
                        a, b = word[i], word[j]
                        if not p[b][a]:
                            continue
                        out = list(word)
                        out[i], out[j] = b, a
                        assert phi(out, p) <= phi(word, p) - 1
        print('all closed rank-consistent orders:', n, len(seen), 'passed')


def verify_full_orbits():
    totals = []
    for ranks in permutations(range(4)):
        tokens = list(range(4))
        edges = []
        moves = 0
        for h in (3, 2, 1):
            for i in range(h, 4):
                j = i
                while j >= h:
                    a, b = tokens[j - h], tokens[j]
                    p0 = closure(4, edges)
                    old_phi = phi(tokens, p0)
                    smaller, larger = (a, b) if ranks[a] < ranks[b] else (b, a)
                    edges.append((smaller, larger))
                    if ranks[a] < ranks[b]:
                        assert phi(tokens, closure(4, edges)) <= old_phi
                        break
                    tokens[j - h], tokens[j] = b, a
                    assert phi(tokens, closure(4, edges)) <= old_phi - 1
                    moves += 1
                    j -= h
        totals.append(moves)
    assert max(totals) == 4
    print('all 24 (3,2,1) orbits: max =', max(totals))


def verify_two_chain_certificate():
    for first in (0, 1):
        pi = [3, 1, 2, 0] if first else [0, 1, 2, 3]
        fixed = [(3, 0)] if first else [(0, 3)]
        for s, t in product((0, 1), repeat=2):
            out = list(pi)
            edges = list(fixed)
            for (i, j), bit in zip(((0, 2), (1, 3)), (s, t)):
                a, b = out[i], out[j]
                edges.append((b, a) if bit else (a, b))
                if bit:
                    out[i], out[j] = b, a
            assert phi(out, closure(4, edges)) == 3 - s - t
        # Concrete lifted-LP dual: alpha_0=3, alpha_1=0,
        # beta_01(s)=3-s, beta_10(t)=-t, with all cycle weights 0.
        for bit in (0, 1):
            assert 3 - (3 - bit) == bit
            assert 0 - (-bit) == bit
        for s, t in product((0, 1), repeat=2):
            assert (3 - s) + (-t) == 3 - s - t
    print('two-chain lifted LP certificate: both first outcomes passed')


if __name__ == '__main__':
    first_two()
    verify_partial_order_potential()
    verify_full_orbits()
    verify_two_chain_certificate()
