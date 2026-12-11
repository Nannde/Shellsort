"""Exact integer verification of real balanced-window periodic shadows."""
from itertools import permutations


def at(x, i):
    k, r = divmod(i, len(x))
    return x[r]+k*len(x)


def inverse(x, v):
    k, r = divmod(v, len(x))
    return x.index(r)+k*len(x)


def held(x, g):
    return all(at(x, i) < at(x, i+g) for i in range(len(x)))


def shadow(x, q, u):
    positions = [inverse(x, v) for v in range(u, u+q)]
    if len(set(p % q for p in positions)) != q:
        return None
    z = [None]*q
    for v, p in zip(range(u, u+q), positions):
        copy, residue = divmod(p, q)
        z[residue] = v-copy*q
    assert sorted(v % q for v in z) == list(range(q))
    assert all(at(z, p) == v for v, p in zip(range(u, u+q), positions))
    return tuple(z)


def step(x, g):
    n = len(x)
    L = [at(x, i-g) > x[i] for i in range(n)]
    R = [x[i] > at(x, i+g) for i in range(n)]
    assert not any(a and b for a, b in zip(L, R))
    y = tuple(at(x, i-g) if L[i] else at(x, i+g) if R[i] else x[i]
              for i in range(n))
    return y, tuple(-g if a else g if b else 0 for a, b in zip(L, R))


def verify(x, q, u, g):
    z = shadow(x, q, u)
    if z is None:
        return False
    for h in range(1, len(x)+q+1):
        if held(x, h):
            assert held(z, h)
    y, moves = step(x, g)
    zz, shadow_moves = step(z, g)
    for v in range(u, u+q):
        p = inverse(x, v)
        assert moves[p % len(x)] == shadow_moves[p % q]
        new_p = p+moves[p % len(x)]
        assert at(y, new_p) == at(zz, new_p) == v
    assert shadow(y, q, u) == zz
    return True


if __name__ == '__main__':
    checks = sources = 0
    for n in range(3, 8):
        for q in range(2, min(n, 5)):
            for x in permutations(range(n)):
                if not held(x, q):
                    continue
                for u in range(n):
                    if shadow(x, q, u) is not None:
                        sources += 1
                    for g in range(1, n):
                        if held(x, 2*g) and held(x, 3*g):
                            checks += verify(x, q, u, g)
        print(dict(n=n, sources=sources, matching_shadow_passes=checks), flush=True)
    print(dict(status='PASS', sources=sources, matching_shadow_passes=checks,
               scope='finite identity verification, no fee estimate'), flush=True)
