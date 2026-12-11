"""Fresh arithmetic and literal heap checks; no frozen imports/registrations."""
from collections import Counter
from itertools import product
from random import Random


def gaps(k):
    return {2**a*3**(k-a) for a in range(k+1)}


def incomparables(x, allowed):
    n = len(x)
    order = sorted(range(n), key=x.__getitem__)
    pred = [0]*n
    lower = []
    for v in order:
        pv = 0
        for u in lower:
            if abs(v-u) not in allowed:
                pv |= (1 << u) | pred[u]
        pred[v] = pv
        lower.append(v)
    return {(u,v) for u in range(n) for v in range(u+1,n)
            if abs(u-v) in allowed and not (pred[u]>>v&1 or pred[v]>>u&1)}


def arithmetic():
    largest = (0, None)
    checked = 0
    for k in range(19):
        d = gaps(k)
        signed = tuple(d) + tuple(-g for g in d)
        counts = Counter(sum(t) for t in product(signed, repeat=3))
        for h, count in counts.items():
            if h and abs(h) not in d:
                assert count <= 64, (k,h,count)
                checked += 1
                if count > largest[0]:
                    largest = count, (k,h)
    return checked, largest


def flips():
    rng = Random(19101986)
    checked = 0
    largest = (0, None)
    for n in (8,16,32,64):
        for k in range(7):
            d = gaps(k)
            for trial in range(80):
                x = list(range(n)); rng.shuffle(x)
                rank = rng.randrange(n-1)
                a, c = x.index(rank), x.index(rank+1)
                old = incomparables(x,d)
                x[a],x[c] = x[c],x[a]
                new = incomparables(x,d)
                if abs(a-c) in d:
                    assert old == new
                else:
                    activated = {e for e in new-old if a not in e and c not in e}
                    destroyed = {e for e in old-new if a not in e and c not in e}
                    assert len(activated) <= 64 and len(destroyed) <= 64
                    for u,v in activated | destroyed:
                        assert abs(u-v) in d
                        assert ((abs(c-u) in d and abs(v-a) in d)
                                or (abs(c-v) in d and abs(u-a) in d))
                    value = max(len(activated),len(destroyed))
                    if value > largest[0]:
                        largest = value, (n,k,a,c,trial)
                checked += 1
    return checked, largest


if __name__ == '__main__':
    print('signed triples:', arithmetic(), flush=True)
    print('ordinary adjacent flips:', flips(), flush=True)
