"""Independent literal checks of the paid matching compiler.

The small test B_q's are supplied explicitly.  They are NOT substitutes
for the finite-N sparse tube-selection proof in the companion note.
No frozen driver, verifier, registration, or audit file is imported.
"""

from itertools import permutations, product
from random import Random


def compiled_word(n, stage_sets, cutoff):
    held = [False] * n
    if n:
        held[0] = True
    result = []
    events = []

    def isheld(g):
        return g >= n or held[g]

    def acquire(g, stage):
        if isheld(g):
            return
        acquire(2 * g, stage)
        acquire(3 * g, stage)
        assert isheld(2 * g) and isheld(3 * g)
        result.append(g)
        events.append(stage)
        for h in range(g, n):
            if held[h - g]:
                held[h] = True

    for q in sorted(stage_sets, reverse=True):
        acquire(q, q)
        for a in sorted(stage_sets[q]):
            acquire(q + a, q)
        assert all(isheld(q + a) for a in stage_sets[q])
        assert isheld(q)

    anchors = set()
    a = 1
    while a < cutoff:
        b = a
        while b < cutoff:
            anchors.add(b)
            b *= 3
        a *= 2
    for g in sorted(anchors, reverse=True):
        acquire(g, 0)
    assert n <= 1 or held[1]
    assert len(result) == len(set(result))
    assert all(g >= stage for g, stage in zip(result, events) if stage)
    return result, events


def run(source, gaps, stages):
    x = list(source)
    n = len(x)
    cost = 0
    binary = len(set(x)) <= 2
    qrank = sum((i - v) ** 2 for i, v in enumerate(x)) if not binary else None
    for g, stage in zip(gaps, stages):
        assert all(x[i] <= x[i + 2 * g] for i in range(max(0, n - 2 * g)))
        assert all(x[i] <= x[i + 3 * g] for i in range(max(0, n - 3 * g)))
        used = set()
        drop = 0
        for i in range(n - g):
            j = i + g
            if x[i] > x[j]:
                assert i not in used and j not in used
                used.update((i, j))
                drop += 2 * g * (x[i] - x[j])
                x[i], x[j] = x[j], x[i]
                cost += 1
        assert all(x[i] <= x[i + g] for i in range(n - g))
        if not binary:
            newq = sum((i - v) ** 2 for i, v in enumerate(x))
            assert qrank - newq == drop
            qrank = newq
    assert x == sorted(x)
    return cost


def main():
    histories = 0
    for n in range(2, 9):
        top = 1 << (n - 1).bit_length() - 1
        # Dense test sets exercise the recursive mechanism only.
        sets = {q: tuple(range(1, q)) for q in (2, 4, 8) if q <= top}
        gaps, stages = compiled_word(n, sets, 16)
        for source in permutations(range(n)):
            run(source, gaps, stages)
            histories += 1
        for source in product((0, 1), repeat=n):
            run(source, gaps, stages)
            histories += 1

    rng = Random(1910192041)
    for n in (16, 32, 64, 128):
        sets = {}
        q = 2
        while q < n:
            residues = list(range(1, q))
            rng.shuffle(residues)
            sets[q] = tuple(residues[: min(len(residues), 7)])
            q *= 2
        gaps, stages = compiled_word(n, sets, n)
        for _ in range(80):
            source = list(range(n))
            rng.shuffle(source)
            run(source, gaps, stages)
            histories += 1
    print({"literal_histories": histories,
           "status": "all actual parents, matching sites, Q drops, and sorting checked",
           "scope": "compiler only; no ordinary thin bound inferred"})


if __name__ == "__main__":
    main()
