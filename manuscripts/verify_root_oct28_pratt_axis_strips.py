"""Independent literal histories for bounded-width Pratt axis strips."""
from pathlib import Path
from math import isqrt
from random import Random
import json


def word(n, left, bottom):
    result = []
    a = 0; u = 1
    while u < n:
        b = 0; v = u
        while v < n:
            if a <= left or b <= bottom:
                result.append((v, a, b))
            b += 1; v *= 3
        a += 1; u *= 2
    return sorted(result, reverse=True)


def run(x, g):
    w = c = 0
    for i in range(g, len(x)):
        key = x[i]; j = i
        while j >= g:
            c += 1
            if x[j-g] < key:
                break
            x[j] = x[j-g]; j -= g; w += 1
        x[j] = key
    return w, c, max(0, len(x)-g)


def check(n, left, bottom, rng=None):
    original = list(range(n))
    g = p = d = P = bank = None
    if rng is None:
        assert n >= 256*2**left*3**bottom
        # Largest dyadic d with 16*d^2*3^bottom <= n*2^left.
        d = 1
        while 16*(2*d)**2*3**bottom <= n*2**left:
            d *= 2
        assert d >= 2**(left+2)
        P = 1
        while P*2**(left+1) <= d:
            P *= 3
        p = 3**bottom*P
        g = d//2*3**bottom
        inv = pow(p, -1, d)
        raw = [i-(p-1)*((i*inv) % d) for i in range(n)]
        assert len(set(raw)) == n
        for rank, i in enumerate(sorted(range(n), key=raw.__getitem__)):
            original[i] = rank
        assert all(original[i] < original[i+d] for i in range(n-d))
        assert all(original[i] < original[i+p] for i in range(n-p))
        bank = ((n-p*d)//d)*(d//2)*((P-1)//2)
        assert 8*bank >= n*(P-1)
    else:
        rng.shuffle(original)
    x = original[:]
    W = C = S = target = inert = boundary = 0
    for gap, a, b in word(n, left, bottom):
        if b == bottom and a > left:
            parent = 2**left
            while parent <= gap:
                parent *= 3
            own_parent = 2*gap
            coefficient = parent//(2**left*3**bottom)
            certificate = n*((coefficient-1)//2)
            boundary += 1
        elif a == left and b > bottom:
            parent = 3**bottom
            while parent <= gap:
                parent *= 2
            own_parent = 3*gap
            coefficient = parent//(2**left*3**bottom)
            certificate = n*(coefficient-1)
            boundary += 1
        else:
            parent = 2*gap; own_parent = 3*gap
            certificate = n//2
        assert all(x[i] < x[i+parent] for i in range(n-parent))
        assert all(x[i] < x[i+own_parent] for i in range(n-own_parent))
        w, c, s = run(x, gap)
        assert w <= certificate
        assert 2*gap*w <= n*n
        if (b == bottom and a > left) or (a == left and b > bottom):
            assert w*2**left*3**bottom <= 2*n*gap
        if rng is None:
            if gap > g:
                assert w == 0 and x == original
                inert += 1
            if gap == g:
                target = w
                assert w >= bank
        W += w; C += c; S += s
    assert x == list(range(n))
    return dict(n=n, left_width=left, bottom_width=bottom, random_original=rng is not None,
                selected_gap=g, period=d, parent=p, reduced_parent=P,
                protected_pairs=bank, target_moves=target,
                inert_prefix_passes=inert, boundary_passes=boundary,
                passes=len(word(n,left,bottom)), moves=W, comparisons=C, scans=S)


def main():
    rng = Random(281139)
    rows = [check(256*6**k+extra, k, k) for k in range(4) for extra in [0, 1]]
    rows += [check(n, k, k, rng) for n in [127, 256, 513, 1024, 4097]
             for k in range(6)]
    for left, bottom in [(0,2), (2,0), (1,3), (3,1), (4,0), (0,4), (2,3), (4,2)]:
        rows.append(check(256*2**left*3**bottom+1, left, bottom))
        rows.append(check(1025, left, bottom, rng))
    result = dict(status='passed', complete_histories=len(rows),
                  actual_passes=sum(r['passes'] for r in rows),
                  actual_parent_order_checks=2*sum(r['passes'] for r in rows),
                  inert_prefix_passes=sum(r['inert_prefix_passes'] for r in rows),
                  results=rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'results'}))


if __name__ == '__main__':
    main()
