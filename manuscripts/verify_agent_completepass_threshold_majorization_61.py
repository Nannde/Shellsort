"""Exhaustive checkpoint audit for threshold majorization.

This checks complete q-pass endpoints from m-sorted checkpoints.  It also
records the two counterexamples showing why an intermediate swap or a general
rank interval cannot replace the checkpoint theorem.
"""

from itertools import permutations


def m_sorted(x, m):
    return all(x[i] < x[i + m] for i in range(len(x) - m))


def q_pass(x, q):
    z = list(x)
    events = []
    for start in range(q):
        for pos in range(start + q, len(z), q):
            j = pos
            while j >= start + q and z[j - q] > z[j]:
                i = j - q
                events.append((i, j, z[i], z[j]))
                z[i], z[j] = z[j], z[i]
                j -= q
    return tuple(z), events


def profile(x, m, ell):
    return tuple(sum(v < ell for v in x[r::m]) for r in range(m))


def tails(c):
    return tuple(sum(max(v - k, 0) for v in c) for k in range(max(c) + 1))


def energy_profile(x, m):
    """E[a] = sum residue low-heights squared for ranks < a."""
    return tuple(sum(v * v for v in profile(x, m, a)) for a in range(len(x) + 1))


def positions(x):
    out = [None] * len(x)
    for p, a in enumerate(x):
        out[a] = p
    return out


def exhaustive(max_n=7):
    cases = 0
    checkpoints = 0
    for n in range(2, max_n + 1):
        for m in range(2, n + 1):
            for x in permutations(range(n)):
                if not m_sorted(x, m):
                    continue
                cases += 1
                # The row-displacement interface is for close records
                # q>=m/2; much smaller q can make one token travel in
                # both directions during insertion.
                for q in range((m + 1) // 2, m):
                    y, _ = q_pass(x, q)
                    # The retained-anchor endpoint is required by the lemma.
                    assert m_sorted(y, m), (n, m, q, x, y)
                    E0, E1 = energy_profile(x, m), energy_profile(y, m)
                    D = tuple(a - b for a, b in zip(E0, E1))
                    assert all(v >= 0 for v in D)
                    p0, p1 = positions(x), positions(y)
                    k0 = [p // m for p in p0]
                    k1 = [p // m for p in p1]
                    assert all(D[a + 1] - D[a] == 2 * (k0[a] - k1[a])
                               for a in range(n))
                    tv = sum(abs(D[a + 1] - D[a]) for a in range(n))
                    net_steps = sum(abs(p1[a] - p0[a]) // q for a in range(n))
                    W = sum(1 for _ in q_pass(x, q)[1])
                    assert W <= net_steps
                    assert W <= n + tv
                    for ell in range(1, n):
                        c0 = profile(x, m, ell)
                        c1 = profile(y, m, ell)
                        assert sum(c0) == sum(c1)
                        t0, t1 = tails(c0), tails(c1)
                        assert all(a >= b for a, b in zip(t0, t1)), (
                            n, m, q, x, y, ell, c0, c1, t0, t1
                        )
                        assert sum(v * v for v in c1) <= sum(v * v for v in c0)
                    checkpoints += 1
    return cases, checkpoints


def explicit_counterexamples():
    # Intermediate q-swap can break the old anchor even though the completed
    # pass restores it.
    x = (4, 0, 1, 5, 2, 3)
    y, events = q_pass(x, 2)
    assert m_sorted(x, 3) and m_sorted(y, 3)
    assert events[0] == (0, 2, 4, 1)
    mid = list(x)
    mid[0], mid[2] = mid[2], mid[0]
    assert not m_sorted(mid, 3)

    # A general rank interval can gain squared residue concentration.
    x = (1, 2, 0, 4, 5, 3)
    mid = list(x)
    mid[0], mid[2] = mid[2], mid[0]
    I = range(1, 4)
    c0 = tuple(sum(v in I for v in x[r::3]) for r in range(3))
    c1 = tuple(sum(v in I for v in mid[r::3]) for r in range(3))
    assert c0 == (1, 1, 1) and c1 == (0, 1, 2)
    assert sum(v * v for v in c0) == 3 and sum(v * v for v in c1) == 5

    # Positive far score with every endpoint threshold square flat.
    x = (5, 0, 1, 4, 6, 2, 3, 7)
    y, events = q_pass(x, 3)
    assert events[0] == (0, 3, 5, 4)
    i, j, a, b = events[0]
    score = min(1, max(0, (i - a) / 3)) + min(1, max(0, (b - j) / 3))
    assert score == 1 / 3
    c0 = profile(x, 4, 5)
    c1 = profile(tuple([4, 0, 1, 5, 6, 2, 3, 7]), 4, 5)
    assert c0 == (0, 2, 2, 1) and c1 == (1, 2, 2, 0)
    assert sum(v * v for v in c0) == sum(v * v for v in c1) == 9

    # A positive far first swap can be completely flat in all endpoint
    # threshold squares, even though the full checkpoint drop profile is
    # nontrivial at other ranks.
    x = (10, 0, 1, 2, 3, 4, 5, 9, 11, 6, 7, 8)
    y, events = q_pass(x, 7)
    assert events[0] == (0, 7, 10, 9)
    assert len(events) == 1
    assert y == (9, 0, 1, 2, 3, 4, 5, 10, 11, 6, 7, 8)
    assert m_sorted(x, 8) and m_sorted(y, 8)
    assert min(1, (9 - 7) / 7) == 2 / 7
    assert energy_profile(x, 8) == energy_profile(y, 8)


if __name__ == "__main__":
    explicit_counterexamples()
    cases, checkpoints = exhaustive(7)
    print({"all_checks_passed": True, "m_sorted_cases": cases,
           "checkpoint_passes": checkpoints})
