"""Finite audit of the product-grid rectangle extraction.

The input is the frontier source for a smaller origin rectangle.  The word
contains the complete product grid below N in a randomized divisibility
linear extension.  Gaps outside the rectangle must be inert because they are
multiples of R or P.
"""
from random import Random

from verify_root_oct28_ferrers_frontier import row_map


def source(A, B, m, K, R):
    out = []
    for i in range(R):
        z = i
        for b in range(K - 1, -1, -1):
            z = row_map(z, B ** b, B, A ** m)
        out.append(z - i)
    return out


def insertion(x, g):
    w = 0
    for i in range(g, len(x)):
        key = x[i]
        j = i
        while j >= g and x[j - g] > key:
            x[j] = x[j - g]
            j -= g
            w += 1
        x[j] = key
    return w


def grid(N, A, B):
    out = []
    a = 0
    while A ** a < N:
        b = 0
        while A ** a * B ** b < N:
            out.append((a, b, A ** a * B ** b))
            b += 1
        a += 1
    return out


def topo(cells, rng):
    left = set(cells)
    out = []
    while left:
        coords = {(x[0], x[1]) for x in left}
        ready = [c for c in left if
                 (c[0] + 1, c[1]) not in coords and
                 (c[0], c[1] + 1) not in coords]
        c = rng.choice(ready)
        out.append(c)
        left.remove(c)
    return out


def check(A, B, m, K, rng):
    R, P = A ** m, B ** K
    n = 12 * R * P + 19
    v = source(A, B, m, K, R)
    raw = [i + v[i % R] for i in range(n)]
    rank = {z: i for i, z in enumerate(sorted(raw))}
    x = [rank[z] for z in raw]
    all_cells = grid(n, A, B)
    # Any randomized divisibility linear extension is allowed.  Outside the
    # origin rectangle every gap is a multiple of R or P, hence inert.
    word = topo(all_cells, rng)
    rectangle = {A ** a * B ** b for a in range(m) for b in range(K)}
    outside_moves = 0
    rectangle_moves = 0
    for a, b, g in word:
        w = insertion(x, g)
        if g in rectangle:
            rectangle_moves += w
        else:
            outside_moves += w
    assert x == list(range(n))
    assert outside_moves == 0
    assert rectangle_moves > 0
    return dict(A=A, B=B, m=m, K=K, n=n, R=R, P=P,
                rectangle_cells=len(rectangle), moves=rectangle_moves,
                outside_moves=outside_moves)


def main():
    rng = Random(281029)
    rows = [check(2, 3, 2, 2, rng), check(3, 2, 2, 2, rng),
            check(2, 3, 4, 3, rng), check(4, 3, 3, 3, rng)]
    assert all(r["outside_moves"] == 0 for r in rows)
    print({"status": "PASS", "histories": len(rows), "rows": rows})


if __name__ == "__main__":
    main()
