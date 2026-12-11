"""Literal finite audit for the grid-augmented Ferrers corollary.

Extra gaps are chosen from the two period ideals kR or kP and are
interleaved arbitrarily with a maximal-cell order.  They must be inert on the
same ranked frontier source, while the Ferrers cells still produce the
frontier moves.
"""
from random import Random


def row_map(i, q, B, R):
    if R == 1:
        return i
    return i + q * ((B - 1) * (R - 1) // 2 -
                    (B - 1) * ((pow(B * q, -1, R) * i) % R))


def source(A, B, h, R):
    v = []
    for i in range(R):
        z = i
        for b in range(len(h) - 1, -1, -1):
            z = row_map(z, B ** b, B, A ** h[b])
        v.append(z - i)
    return v


def insertion(x, g):
    w = c = 0
    for i in range(g, len(x)):
        key = x[i]
        j = i
        while j >= g:
            c += 1
            if x[j - g] < key:
                break
            x[j] = x[j - g]
            j -= g
            w += 1
        x[j] = key
    return w, c, max(0, len(x) - g)


def maximal_cells(A, B, h, rng):
    left = {(a, b) for b, z in enumerate(h) for a in range(z)}
    out = []
    while left:
        ready = [c for c in left if all(q not in left for q in
                  ((c[0] + 1, c[1]), (c[0], c[1] + 1)))]
        c = rng.choice(ready)
        out.append(A ** c[0] * B ** c[1])
        left.remove(c)
    return out


def check(A, B, h, rng):
    R = A ** max(h)
    P = B ** len(h)
    n = 12 * R * P + 17
    v = source(A, B, h, R)
    raw = [i + v[i % R] for i in range(n)]
    rank = {z: i for i, z in enumerate(sorted(raw))}
    x = [rank[z] for z in raw]
    cells = maximal_cells(A, B, h, rng)
    extras = [R, 2 * R, P, 2 * P, 3 * R, R + P, 2 * R + P]
    # Every extra is a period multiple and is inserted at an arbitrary point.
    word = []
    for i, g in enumerate(cells):
        if i < len(extras):
            word.append(extras[i])
        word.append(g)
    W = C = S = 0
    extra_moves = 0
    cell_moves = []
    for g in word:
        w, c, s = insertion(x, g)
        W += w
        C += c
        S += s
        if g in extras:
            extra_moves += w
        else:
            cell_moves.append(w)
    assert extra_moves == 0
    assert x == list(range(n))
    assert len(cell_moves) == len(cells)
    assert all(w > 0 for w in cell_moves)
    return dict(A=A, B=B, heights=h, n=n, R=R, P=P,
                cells=len(cells), extras=len(word) - len(cells),
                moves=W, comparisons=C, scans=S, extra_moves=extra_moves)


def main():
    rng = Random(281028)
    rows = []
    for A, B, h in [(2, 3, [3, 2, 1]), (3, 2, [3, 2, 1]),
                    (4, 3, [3, 2, 1]), (5, 3, [2, 2, 1]),
                    (4, 9, [2, 2, 1])]:
        rows.append(check(A, B, h, rng))
    assert all(r["extra_moves"] == 0 for r in rows)
    print({"status": "PASS", "histories": len(rows), "rows": rows})


if __name__ == "__main__":
    main()
