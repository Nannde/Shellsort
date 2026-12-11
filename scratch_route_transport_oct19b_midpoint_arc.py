"""Fresh actual midpoint arc identities; no frozen imports or artifacts."""
from random import Random


def arcs(row, h):
    return [(row[i+h], row[i]) for i in range(len(row)-h)
            if row[i] > row[i+h]]


def interlace(a, b):
    c, d = a; e, f = b
    return c < e < d < f or e < c < f < d


def cross_count(row1, row2, h):
    z = arcs(row1, h) + arcs(row2, h)
    return sum(interlace(a, b) for i, a in enumerate(z) for b in z[i+1:])


def span(row1, row2, h):
    return sum(b-a for a, b in arcs(row1, h)+arcs(row2, h))


def bank(row1, row2, offset):
    row1 = list(row1); row2 = list(row2); events = []
    for i in range(len(row1)-offset):
        j = i+offset
        if row1[i] > row2[j]:
            events.append((i, j, row1[i], row2[j]))
            row1[i], row2[j] = row2[j], row1[i]
    return row1, row2, events


def main():
    rng = Random(2026101971); runs = successes = 0
    for q in range(2, 50):
        for _ in range(80):
            z = rng.sample(range(2*q), 2*q)
            L, R, _ = bank(z[:q], z[q:], 0)
            h = rng.randrange(1, (q+1)//2+1)
            alpha = rng.randrange(0, q-2*h+1) if 2*h <= q else 0
            beta = alpha+2*h
            if beta > q:
                continue
            L, R, _ = bank(L, R, alpha)
            if beta < q:
                L, R, _ = bank(L, R, beta)
            c = alpha+h
            before_x = cross_count(L, R, h)
            before_span = span(L, R, h)
            LL, RR, events = bank(L, R, c)
            for i, j, A, B in events:
                C, D = L[i+h], R[i+alpha]
                assert C < B < A < D
                if i >= h:
                    assert L[i-h] < B
                if j+h < q:
                    assert A < R[j+h]
            assert before_span-span(LL, RR, h) == 2*sum(A-B for _, _, A, B in events)
            assert before_x-cross_count(LL, RR, h) >= len(events)
            runs += 1; successes += len(events)
    bfs_runs = bfs_successes = 0
    for q in (2, 4, 8, 16, 32, 64, 128):
        for _ in range(120):
            z = rng.sample(range(2*q), 2*q)
            L, R, _ = bank(z[:q], z[q:], 0)
            original_pos = {a: i for i, a in enumerate(L+R)}
            outer_pairs = set()
            for depth in range(q.bit_length()-1):
                h = q >> (depth+1)
                colors = [(2*j+1)*h for j in range(1 << depth)]
                rng.shuffle(colors)
                entry_L, entry_R = list(L), list(R)
                for c in colors:
                    LL, RR, events = bank(L, R, c)
                    for i, j, A, B in events:
                        C, D = L[i+h], R[j-h]
                        assert C == entry_L[i+h] and D == entry_R[j-h]
                        assert (C, D) not in outer_pairs
                        outer_pairs.add((C, D))
                        distance = abs(original_pos[C]-original_pos[D])
                        assert distance % (2*h) == h
                    L, R = LL, RR
                    bfs_successes += len(events)
                for row, entry in ((L, entry_L), (R, entry_R)):
                    for i in range(q-h):
                        assert (row[i] > row[i+h]) == (entry[i] > entry[i+h])
            bfs_runs += 1
    print(dict(runs=runs, successes=successes, bfs_runs=bfs_runs,
               bfs_successes=bfs_successes, status='terminal0'))


if __name__ == '__main__':
    main()
