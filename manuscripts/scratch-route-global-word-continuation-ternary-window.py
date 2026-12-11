"""True three-child static fundamental windows; no fee upper asserted.

Every mutation is a real 2g/3g-eligible acquisition from one semigroup.
The returned phases retain exact entry Apéry vectors for fee analysis.
"""
from math import ceil


def priority(d):
    if d == 1:
        return (0,)
    child = priority(d // 3)
    return tuple(3 * r + digit for digit in range(3)
                 for r in (child if digit % 2 == 0 else child[::-1]))


def build(d, R, orientation='reflected', classes=(1, 2)):
    assert d >= 1 and R % d == 1 % d
    if d == 1:
        return dict(word=(), apery=(0,), conductor=0, phases=())
    assert d % 3 == 0
    child = build(d // 3, R, orientation, classes)
    word = [3 * g for g in child['word']]
    w = [r * R for r in range(d)]

    def held(g):
        return g >= w[g % d]

    def acquire(g):
        nonlocal w
        assert not held(g)
        assert held(2 * g) and held(3 * g), (d, R, g)
        old = w
        # One new generator's square already lies in the old semigroup.
        w = [min(old[r], g + old[(r - g) % d]) for r in range(d)]

    # Child passes on each actual physical mod-3 chain are eligible even
    # if a scaled acquisition happens to have become inert via R.
    for g in word:
        if not held(g):
            acquire(g)
    C = child['conductor']
    K = (3 * C + 2 * R + 1) // 2
    entry = tuple(w)
    assert all(held(g) for g in range(3 * C + 2 * R, 3 * C + 2 * R + d))
    byres = {g % d: g for g in range(K, K + d) if g % 3 in classes}
    order = (priority(d) if orientation == 'reflected' else
             tuple(range(d)) if orientation == 'asc' else tuple(range(d-1, -1, -1)))
    active = tuple(byres[r] for r in order if r in byres and not held(byres[r]))
    for g in active:
        acquire(g)
        word.append(g)
    c = max(w) - d + 1
    assert c <= K + (R if set(classes) == {1,2} else 2*R)
    # Independent exact clipping from the true child entry.
    allrep = {g % d: g for g in range(K, K+d) if g % 3 in classes}
    clip = [min([entry[r]] + [k*R+allrep[(r-k) % d]
                             for k in range(3) if (r-k)%d in allrep])
            for r in range(d)]
    assert clip == w
    phases = tuple(dict(p, gaps=tuple(3*g for g in p['gaps']),
                        stride=3*p['stride']) for p in child['phases'])
    phases += (dict(d=d, R=R, stride=1, childC=C, K=K,
                    entry=entry, gaps=active, conductor=c),)
    return dict(word=tuple(word), apery=tuple(w), conductor=c, phases=phases)


if __name__ == '__main__':
    from math import log
    for j in range(1, 8):
        q = 3 ** j
        row = build(q, q + 1)
        print(dict(q=q, passes=len(row['word']), conductor=row['conductor'],
                   exponent=log(max(row['conductor'], 1), q),
                   minimum=min(row['word']),
                   phase_passes=tuple(len(p['gaps']) for p in row['phases'])), flush=True)
