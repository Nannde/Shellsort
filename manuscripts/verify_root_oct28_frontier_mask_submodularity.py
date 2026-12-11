"""Diagnostic audit for the arbitrary-mask frontier inequality.

Conjectural statement under investigation: starting from the full product
frontier source, every selected cell mask and every execution order has total
periodic moves at least base_fee * number_of_selected_cells.  This script
checks exhaustive small masks and randomized larger masks; it is not a proof.
"""
from itertools import product
from random import Random

from verify_root_oct28_ferrers_frontier import ell, ppass, state


def topo_or_random(cells, A, B, rng, arbitrary=False):
    if arbitrary:
        return rng.sample(cells, len(cells))
    left = set(cells)
    out = []
    while left:
        coords = {(c[0], c[1]) for c in left}
        ready = [c for c in left if
                 (c[0] + 1, c[1]) not in coords and
                 (c[0], c[1] + 1) not in coords]
        c = rng.choice(ready)
        out.append(c)
        left.remove(c)
    return out


def exhaustive(A, B, m, K):
    R = A ** m
    full = [(a, b, A ** a * B ** b)
            for b in range(K) for a in range(m)]
    source = state(A, B, [m] * K)
    base = R // A * ell(A, B)
    rng = Random(281031)
    tests = 0
    minimum = None
    for mask in range(1, 1 << len(full)):
        cells = [full[i] for i in range(len(full)) if mask >> i & 1]
        orders = [topo_or_random(cells, A, B, rng, False),
                  topo_or_random(cells, A, B, rng, True)]
        for order in orders:
            v = source[:]
            total = 0
            for _, _, g in order:
                v, fee = ppass(v, g)
                total += fee
            ratio = total / (len(cells) * base)
            minimum = ratio if minimum is None else min(minimum, ratio)
            tests += 1
            assert ratio >= 1 - 1e-12
    return tests, minimum


def randomized(A, B, m, K, trials=1500):
    R = A ** m
    full = [(a, b, A ** a * B ** b)
            for b in range(K) for a in range(m)]
    source = state(A, B, [m] * K)
    base = R // A * ell(A, B)
    rng = Random(281032)
    minimum = None
    for _ in range(trials):
        cells = [c for c in full if rng.random() < rng.random()]
        if not cells:
            continue
        order = topo_or_random(cells, A, B, rng, rng.random() < 0.5)
        v = source[:]
        total = 0
        for _, _, g in order:
            v, fee = ppass(v, g)
            total += fee
        ratio = total / (len(cells) * base)
        minimum = ratio if minimum is None else min(minimum, ratio)
        assert ratio >= 1 - 1e-12
    return minimum


def main():
    e1 = exhaustive(2, 3, 3, 3)
    e2 = exhaustive(3, 2, 3, 3)
    r1 = randomized(2, 3, 4, 4)
    r2 = randomized(3, 2, 4, 4)
    print({"status": "PASS", "exhaustive_2_3": e1,
           "exhaustive_3_2": e2, "random_minima": (r1, r2),
           "scope": "diagnostic only; no asymptotic theorem"})


if __name__ == "__main__":
    main()
