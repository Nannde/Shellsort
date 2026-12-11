"""Mixed-history protected physical-token projection, independent pure check."""
from itertools import combinations, permutations
from random import Random
import json


def gray(n):
    if n == 1:
        return [0]
    a = gray(n // 2)
    return [2*x for x in a] + [2*x+1 for x in a[::-1]]


def gates(m):
    return [(i, m+j) for d in gray(2*m) for i in range(m)
            if 0 <= (j := i+d-m+1) < m]


def trace(src, word):
    a = list(src)
    successes = set()
    dirty = set()
    interference = set()
    for i, j in word:
        if a[i] > a[j]:
            a0, b0 = a[i], a[j]
            successes.add((i, j))
            middle = [v for v in range(len(a)) if b0 < a[v] < a0]
            if middle:
                dirty.update((i, j))
            for v in middle:
                interference.add(frozenset((i, v)))
                interference.add(frozenset((j, v)))
            a[i], a[j] = a[j], a[i]
    return successes, dirty, interference


def check(src, m, word, selected, successes, interference):
    assert not any(e <= selected for e in interference)
    xs = [v for v in selected if v < m]
    ys = [v for v in selected if v >= m]
    induced = {(i, j) for i, j in successes if i in selected and j in selected}
    initial = {(i, j) for i in xs for j in ys if src[i] > src[j]}
    assert induced == initial
    neighborhoods = [{j for i0, j in induced if i0 == i} for i in xs]
    assert all(a <= b or b <= a for a in neighborhoods for b in neighborhoods)
    ds = sorted((len(a) for a in neighborhoods), reverse=True)
    for r, d in enumerate(ds, 1):
        assert r*d <= m
    bound = sum(min(len(ys), m//r) for r in range(1, len(xs)+1))
    assert len(induced) <= bound
    return len(induced), bound


if __name__ == '__main__':
    rng = Random(20261019)
    cases = clean_cases = mixed_nonempty = protected_cases = 0
    for m in (1, 2, 4, 8, 16):
        word = gates(m)
        sources = permutations(range(2*m)) if m <= 2 else (
            rng.sample(range(2*m), 2*m) for _ in range(2000))
        for src in sources:
            h, dirty, inter = trace(src, word)
            clean = set(range(2*m)) - dirty
            w, _ = check(src, m, word, clean, h, inter)
            clean_cases += 1
            mixed_nonempty += bool(dirty and w)
            # A fixed selected set can include nonunit endpoints provided no
            # selected endpoint passed another selected physical token.
            selected = set()
            vertices = list(range(2*m))
            rng.shuffle(vertices)
            for v in vertices:
                if all(frozenset((v, u)) not in inter for u in selected):
                    selected.add(v)
            check(src, m, word, selected, h, inter)
            protected_cases += 1
            cases += 1
    print(json.dumps(dict(scope='Exact protected projection plus inherited '
                               'Gray harmonic bound, no dirty-event payment',
                          inputs=cases, clean_endpoint_sets=clean_cases,
                          mixed_histories_with_nonempty_clean_fee=mixed_nonempty,
                          general_protected_sets=protected_cases), indent=2))
