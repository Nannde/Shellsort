"""Investigate whether reflected odd-phase order compresses both true rays."""
from random import Random


def gray(d):
    if d == 1:
        return [0]
    child = gray(d//2)
    return [2*r for r in child]+[2*r+1 for r in child[::-1]]


def build(d, R, mode, rng):
    if d == 1:
        return dict(word=[], w=[0], c=0, trace=[])
    child = build(d//2, R, mode, rng)
    w, word = [r*R for r in range(d)], []

    def add(g):
        nonlocal w
        assert g < w[g % d]
        assert 2*g >= w[2*g % d] and 3*g >= w[3*g % d]
        old = w
        w = [min(old[r], g+old[(r-g) % d]) for r in range(d)]
        word.append(g)

    for h in child['word']:
        if 2*h < w[2*h % d]:
            add(2*h)
    odds = [r for r in gray(d) if r % 2]
    if mode == 'asc':
        odds.sort()
    if mode == 'desc':
        odds.sort(reverse=True)
    if mode == 'random':
        rng.shuffle(odds)
    trace = []
    for r in odds:
        lo = max((w[2*r % d]+1)//2, (w[3*r % d]+2)//3, r)
        g = r+d*max(0, (lo-r+d-1)//d)
        if g < w[r]:
            add(g)
        E = [w[2*s]//2 for s in range(d//2)]
        O = [(w[2*s+1]-R)//2 for s in range(d//2)]
        ce, co = max(E)-d//2+1, max(O)-d//2+1
        trace.append((r, g, ce, co))
    return dict(word=word, w=w, c=max(w)-d+1, trace=trace)


if __name__ == '__main__':
    rng = Random(261018)
    for J in range(2, 11):
        q, rows = 2**J, []
        for mode in ('gray', 'asc', 'desc', 'random'):
            repeats = 20 if mode == 'random' else 1
            values = [build(q, q+1, mode, rng)['c'] for _ in range(repeats)]
            rows.append((mode, min(values), max(values)))
        print(dict(q=q, results=rows), flush=True)
