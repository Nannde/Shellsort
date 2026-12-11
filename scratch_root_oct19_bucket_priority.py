"""Pure full-support RB compiler with period-universal numerical buckets.

No frozen imports, output files, or asserted asymptotic fee. Held class
candidates are kept literally, so period certificates see a full AP.
"""


def reflected(n):
    if n == 1:
        return [0]
    a = reflected(n // 2)
    return [2*x for x in a] + [2*x+1 for x in reversed(a)]


def priority(m):
    if not m:
        return []
    result = [0]
    lo = 1
    while lo < m:
        size = lo
        result.extend(lo+a for a in reflected(size) if lo+a < m)
        lo *= 2
    return result


def compile_word(q, b=1):
    assert q >= 2 and q & (q-1) == 0
    R = b*q+1
    w = [r*R for r in range(q)]
    word, groups = [], []

    def add(g):
        nonlocal w
        assert 2*g >= w[2*g % q] and 3*g >= w[3*g % q]
        word.append(g)
        old = w
        w = [min(old[r], g+old[(r-g) % q]) for r in range(q)]

    def least(r):
        lower = max((w[2*r % q]+1)//2, (w[3*r % q]+2)//3, r)
        return r+q*max(0, (lower-r+q-1)//q)

    def node(d, scale):
        if d == 1:
            return
        node(d//2, 2*scale)
        z = pow(3, -1, d)
        start = len(word)
        add(least(scale*z))
        groups.append((scale, d, 'seed', tuple(word[start:])))
        if d == 4:
            start = len(word)
            add(least(scale))
            groups.append((scale, d, 'small', tuple(word[start:])))
        if d < 8:
            return
        for c in (7, 5, 1, 3):
            lower = (R+2)//3 + (4 if c in (7, 5) else 5)*d
            base = lower+(c-lower) % 8
            support = [scale*(base+8*i) for i in range(d//8)]
            assert all(2*g >= w[2*g % q] and
                       3*g >= w[3*g % q] for g in support)
            # All ordinary G pair and triple barriers at this real entry.
            assert all(g+h >= w[(g+h) % q]
                       for g in support for h in support)
            assert all(g+h+k >= w[(g+h+k) % q]
                       for g in support for h in support for k in support)
            start = len(word)
            for index in priority(len(support)):
                add(support[index])
            groups.append((scale, d, c, tuple(word[start:])))
    node(q, 1)
    assert max(w)-q+1 <= 12*R
    return word, w, groups


def sort_gap(x, g):
    a = list(x)
    swaps = 0
    for i in range(g, len(a)):
        j = i
        while j >= g and a[j-g] > a[j]:
            a[j-g], a[j] = a[j], a[j-g]
            j -= g
            swaps += 1
    return a, swaps
