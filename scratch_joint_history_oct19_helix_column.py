"""Actual fixed-q helix column fee against checkpoint path entropy.

Independent unregistered exploratory tool. Entry holds q and h=3g,
q=3^r-1, h divides q+1. Columns use full finite insertion passes.
Entropy is computed from the ONE actual global numeric rank path.
"""
import argparse
import heapq
import json
import math
import random


def held(x, g):
    return all(x[i] <= x[i+g] for i in range(len(x)-g))


def path_entropy(x, q, h):
    assert (q+1) % h == 0
    L = (q+1)//h
    d = [L]*h
    d[0] -= 1
    pos = [0]*len(x)
    for i, v in enumerate(x):
        pos[v] = i
    total = 0.0
    for i in pos:
        r = i % h
        dep = (r+1) % h
        assert d[dep] > 0, (q, h, i, d)
        total += math.log(d[dep])
        d[dep] -= 1
        d[r] += 1
    return total


def sample(n, q, h, rng, mode):
    indeg = [int(i >= q)+int(i >= h) for i in range(n)]
    ready = []
    def push(i):
        pri = rng.random() if mode == 'random' else -i
        heapq.heappush(ready, (pri, i))
    for i in range(min(q, h, n)):
        push(i)
    x = [None]*n
    for rank in range(n):
        _, i = heapq.heappop(ready)
        x[i] = rank
        for j in (i+q, i+h):
            if j < n:
                indeg[j] -= 1
                if indeg[j] == 0:
                    push(j)
    assert held(x, q) and held(x, h)
    return x


def column(x, q, g):
    assert held(x, q) and held(x, 3*g)
    hf = path_entropy(x, q, 3*g)
    hc = path_entropy(x, q, g)
    assert hc+1e-7 >= hf
    # A coefficient >=2q is in <q,3>; these q are2 mod3.
    top = 1
    while top < 2*q:
        top *= 2
    moves = 0
    events = []
    while top > 1:
        top //= 2
        gap = top*g
        assert held(x, 2*gap) and held(x, 3*gap)
        w = 0
        used = set()
        for i in range(len(x)-gap):
            if x[i] > x[i+gap]:
                assert i not in used and i+gap not in used
                used.update((i, i+gap))
                x[i], x[i+gap] = x[i+gap], x[i]
                w += 1
        assert held(x, gap) and held(x, q)
        moves += w
        events.append((gap, w))
    assert held(x, g)
    assert abs(path_entropy(x, q, g)-hc) < 1e-7
    return {'moves': moves, 'entropy_gain': hc-hf,
            'ratio': moves/(len(x)+hc-hf), 'events': events}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-r', type=int, default=6)
    ap.add_argument('--periods', type=int, default=20)
    args = ap.parse_args()
    rng = random.Random(191957)
    for r in range(2, args.max_r+1):
        q = 3**r-1
        for s in sorted({0, max(0, r//2-1), r-1}):
            g = 3**s
            n = args.periods*q
            for mode in ('random', 'max'):
                x = sample(n, q, 3*g, rng, mode)
                data = column(x, q, g)
                print(json.dumps({'r': r, 'q': q, 'g': g,
                                  'mode': mode, 'n': n, **data}), flush=True)
