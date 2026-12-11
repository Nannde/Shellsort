"""Literal ordinary numeric biclique lift into the entire paid two-bank word."""
from importlib.util import spec_from_file_location, module_from_spec
from itertools import permutations
from random import Random
from heapq import heappush, heappop

spec = spec_from_file_location('two_bank', 'scratch-route-global-positive-two-bank.py')
two_bank = module_from_spec(spec)
spec.loader.exec_module(two_bank)


def old(h, d, R):
    return h == 0 or h > 0 and (h % d == 0 or
           h % 2 == 0 and h >= 2*R or h >= R and (h-R) % d == 0 or
           h % 2 == 1 and h >= 3*R)


def source(d, R, m, order):
    assert d >= 4 and d & (d-1) == 0 and 1 <= m <= d//4
    G = list(range(R+2, R+d, 2))
    offset = d
    X = [offset+2*i for i in range(m)]
    Y = [offset+R+2*m+2*j for j in range(m)]
    selected = X+Y
    T = set(selected)
    A = {y-g for y in Y for g in G}-T
    B = {x+g for x in X for g in G}-T
    assert min(A | T | B) >= 0
    n = max(A | T | B)+1
    assert n <= 3*d+2*R
    assert all(not old(abs(a-b), d, R) for a in T for b in T if a != b)
    assert all(not old(a-t,d,R) for t in T for a in A)
    assert all(not old(t-b,d,R) for b in B for t in T)
    assert all(not old(a-b,d,R) for b in B for a in A)
    D = {i for i in range(n) if i not in T and
         any(old(j-i,d,R) for j in A | T)}
    assert A <= D and not B & D
    assert all(not old(j-i,d,R) for i in T for j in D)
    # Physical order is already a topological ordering of every old edge.
    positions = sorted(D) + [selected[k] for k in order]
    positions += [i for i in range(n) if i not in D | T]
    y = [None]*n
    for rank,i in enumerate(positions):
        y[i] = rank
    assert sorted(y) == list(range(n))
    for h in range(1,n):
        if old(h,d,R):
            assert all(y[i] < y[i+h] for i in range(n-h))
    return y, X, Y


def check(d, m, order, b=1):
    R = b*d+1
    compiled = two_bank.build(d,R)
    start = compiled['phases'][-1]['middle']
    x, X, Y = source(d,R,m,order)
    current = x[:]
    target = {i for i in X+Y}
    shadow = {i:x[i] for i in target}
    actual_events, shadow_events = [], []
    prefix_moves = 0
    for t,g in enumerate(compiled['word']):
        if t >= start:
            for i in X:
                j = i+g
                if j in shadow and j in Y and shadow[i] > shadow[j]:
                    shadow_events.append((t,i,j,shadow[i],shadow[j]))
                    shadow[i],shadow[j] = shadow[j],shadow[i]
        for j in range(g,len(current)):
            k = j
            while k >= g and current[k-g] > current[k]:
                i = k-g
                if t < start:
                    prefix_moves += 1
                if i in target or k in target:
                    assert i in X and k in Y, (d,m,order,t,g,i,k)
                    actual_events.append((t,i,k,current[i],current[k]))
                current[i], current[k] = current[k], current[i]
                k -= g
    assert prefix_moves == 0
    assert actual_events == shadow_events
    assert all(current[i] == shadow[i] for i in target)
    return len(x), len(actual_events), len(compiled['word'])


if __name__ == '__main__':
    rng = Random(181020)
    cases = swaps = passes = 0
    for d in (4,8):
        m = d//4
        for order in permutations(range(2*m)):
            n,w,p = check(d,m,order)
            cases += 1
            swaps += w
            passes += p
    for d in (16,32,64,128):
        for _ in range(20):
            m = rng.randrange(1,d//4+1)
            order = list(range(2*m))
            rng.shuffle(order)
            n,w,p = check(d,m,order,rng.choice((1,2,3)))
            cases += 1
            swaps += w
            passes += p
    print(dict(status='PASS',ordinary_full_word_histories=cases,
               compiled_passes=passes,isolated_numeric_swaps=swaps,
               prefix_moves=0))
