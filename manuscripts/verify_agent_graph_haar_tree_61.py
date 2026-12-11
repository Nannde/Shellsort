"""Actual compatible-history audit of whole-tree Haar energy bounds."""
from itertools import product
from math import comb, cos, log2, pi, sqrt
from random import Random
import numpy as np


def shell(values, gap):
    values = values[:]
    moves = 0
    for i in range(gap, len(values)):
        item = values[i]
        j = i
        while j >= gap and values[j-gap] > item:
            values[j] = values[j-gap]
            moves += 1
            j -= gap
        values[j] = item
    return values, moves


def literal_extension(h, k, offsets, rng):
    size = 2*k*h
    succ = [[] for _ in range(size)]
    indeg = [0]*size
    for gap in [k*h]+[k*h+s for s in offsets]:
        for i in range(size-gap):
            succ[i].append(i+gap)
            indeg[i+gap] += 1
    ready = [i for i in range(size) if indeg[i] == 0]
    values = [-1]*size
    for rank in range(size):
        pos = ready.pop(rng.randrange(len(ready)))
        values[pos] = rank
        for nxt in succ[pos]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                ready.append(nxt)
    return values


def witness(h, k):
    top = range((k-1)*h, k*h)
    initial = list(reversed([r for r in top if r % 2]))
    initial += list(reversed([r for r in top if r % 2 == 0]))
    middle = [v for r in reversed(range((k-1)*h))
              for v in (r+h+k*h, r)]
    last = [r+k*h for r in reversed(range(h)) if r % 2]
    last += [r+k*h for r in reversed(range(h)) if r % 2 == 0]
    order = initial+middle+last
    assert len(order) == len(set(order)) == 2*k*h
    values = [-1]*len(order)
    for rank, pos in enumerate(order):
        values[pos] = rank
    return values


def geometry(h, levels, kind):
    if kind == 'complete':
        edges = [(a,b) for a in range(h) for b in range(a+1,h)]
        degree, gamma = h-1, h
    else:
        edges = sorted({tuple(sorted((a,(a+1) % h))) for a in range(h)})
        degree = 1 if h == 2 else 2
        gamma = 2 if h == 2 else 2-2*cos(2*pi/h)
    q = np.zeros((h, levels, h), dtype=int)
    for c in range(h):
        for ell in range(1, levels+1):
            gap = h//2**ell
            node = c % gap
            for leaf in range(node,h,gap):
                q[c,ell-1,leaf] = 1 if (leaf//gap) % 2 == 0 else -1
    size_sum = 2**(levels+1)-2
    for c in range(h):
        gram = q[c] @ q[c].T
        assert np.array_equal(gram,np.diag([2**ell for ell in range(1,levels+1)]))
        assert all(q[c].sum(axis=1) == 0)
    if kind == 'complete':
        coefficient = sqrt(size_sum/h)
    elif h <= 16:
        lap = np.zeros((h,h))
        for a,b in edges:
            lap[a,a] += 1
            lap[b,b] += 1
            lap[a,b] -= 1
            lap[b,a] -= 1
        inverse = np.linalg.pinv(lap,hermitian=True)
        coefficient2 = 0
        for c in range(h):
            for sign in product((-1,1), repeat=levels):
                f = np.array(sign) @ q[c]
                assert int(f @ f) == size_sum
                coefficient2 = max(coefficient2,float(f @ inverse @ f))
        coefficient = sqrt(coefficient2)
    else:
        coefficient = sqrt(size_sum/gamma)
    assert coefficient <= sqrt(size_sum/gamma)+1e-7
    return edges,degree,gamma,q,coefficient


def audit(values,h,k,levels,kind):
    size = 2*k*h
    offsets = range(1,h) if kind == 'complete' else {1,h-1}
    assert sorted(values) == list(range(size))
    assert all(values[i] < values[i+gap]
               for gap in [k*h]+[k*h+s for s in offsets]
               for i in range(size-gap))
    state,reward = shell(values,h)
    deficit = 3*h*comb(k,2)-reward
    assert deficit >= 0
    actual = []
    for ell in range(1,levels+1):
        state,cost = shell(state,h//2**ell)
        actual.append(cost)
    edges,degree,gamma,q,coefficient = geometry(h,levels,kind)
    energy_budget = 4*degree*(3*deficit+2*h)
    positions = sorted(range(size),key=values.__getitem__)
    heights = np.zeros(h,dtype=int)
    twice = odd_clocks = haar_cost = 0
    energy_roots = 0.0
    for pos in positions:
        c = pos % h
        energy = (int(h*(heights @ heights)-int(heights.sum())**2)
                  if kind == 'complete' else
                  sum(int(heights[a]-heights[b])**2 for a,b in edges))
        assert energy <= energy_budget
        deltas = q[c] @ heights
        path_absolute = sum(abs(int(v)) for v in deltas)
        assert path_absolute <= coefficient*sqrt(energy)+1e-6
        assert path_absolute <= sqrt((2**(levels+1)-2)*energy/gamma)+1e-6
        haar_cost += path_absolute
        energy_roots += sqrt(energy)
        for ell,balance in enumerate(deltas,1):
            gap = h//2**ell
            clock = sum(int(heights[r]) for r in range(c % gap,h,gap))
            parity = clock % 2
            twice += abs(int(balance)-parity)
            odd_clocks += parity
        heights[c] += 1
    assert twice == 2*sum(actual)
    assert odd_clocks == size*levels//2
    assert sum(actual) <= (haar_cost+odd_clocks)/2
    assert sum(actual) <= coefficient*energy_roots/2+size*levels/4+1e-6
    assert sum(actual) <= size*coefficient*sqrt(degree*(3*deficit+2*h))+size*levels/4+1e-6
    assert sum(actual) <= size*sqrt((2**(levels+1)-2)*(3*deficit+2*h)*degree/gamma)+size*levels/4+1e-6
    return reward,actual,size


def main():
    rng = Random(61157)
    cases = cuts = tails = counterexamples = 0
    for h in (2,4,6,8,12,16,24,32):
        levels = 0
        while h % 2**(levels+1) == 0:
            levels += 1
        for k in (2,3,5,8):
            for kind in ('complete','cycle'):
                offsets = range(1,h) if kind == 'complete' else {1,h-1}
                for _ in range(5):
                    values = literal_extension(h,k,offsets,rng)
                    for depth in range(1,levels+1):
                        _,_,count = audit(values,h,k,depth,kind)
                        cases += 1
                        cuts += count
                        tails += depth
    for h in (2,4,8,16,32,64,128,256):
        levels = int(log2(h))
        for k in (2,3,5,8,16):
            values = witness(h,k)
            reward,actual,count = audit(values,h,k,levels,'complete')
            assert reward == 3*h*comb(k,2)
            assert actual[:-1] == [h*(3*k-1)//2]*(levels-1)
            assert actual[-1] == h*h//4+(3*k-2)*h//2
            assert sum(actual) == h*h//4+h*((3*k-1)*levels-1)//2
            initial_positions = sorted(range(len(values)),key=values.__getitem__)[:h//2]
            partial = [0]*h
            for pos in initial_positions:
                partial[pos % h] += 1
            assert partial == [int(c % 2) for c in range(h)]
            assert sum(comb(p,2) for p in partial) == 0
            assert sum(p*p for p in partial) == h//2
            assert sum((partial[a]-partial[b])**2 for a in range(h) for b in range(a+1,h)) == h*h//4
            counterexamples += 1
            cases += 1
            cuts += count
            tails += levels
    print(f'passed {cases} actual compatible tails, {cuts} arrival cuts, '
          f'{tails} actual halving passes, {counterexamples} exact d=0 complete-graph counterexamples')


if __name__ == '__main__':
    main()
