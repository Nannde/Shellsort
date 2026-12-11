"""Pure true-history check for the all-unit Gray harmonic theorem."""
from itertools import permutations, combinations
from importlib.util import spec_from_file_location, module_from_spec

spec = spec_from_file_location('unit_grid', 'scratch-route-inverse-pressure-unit-grid.py')
grid = module_from_spec(spec)
spec.loader.exec_module(grid)


def valuation(x):
    x = abs(x)
    assert x
    return (x & -x).bit_length()-1


def check(source, edges):
    n, m = len(source), len(source)//2
    current = list(source)
    active = set()
    for i,j in edges:
        if current[i] > current[j]:
            if current[i]-current[j] != 1:
                return None
            active.add((i,j-m))
            current[i],current[j] = current[j],current[i]
    assert max(current[:m]) < min(current[m:])
    neighbors = [{j for a,j in active if a == i} for i in range(m)]
    assert all(a <= b or b <= a for a,b in combinations(neighbors,2))
    rectangles = 0
    for x,x1 in combinations(range(m),2):
        common = neighbors[x] & neighbors[x1]
        for y,y1 in combinations(common,2):
            assert valuation(x-x1) != valuation(y-y1)
            rectangles += 1
    order = sorted(range(m), key=lambda i:len(neighbors[i]), reverse=True)
    for r in range(1,m+1):
        rows = order[:r]
        cols = set.intersection(*(neighbors[i] for i in rows))
        sums = [(i+j) % m for i in rows for j in cols]
        assert len(sums) == len(set(sums))
        assert r*len(neighbors[rows[-1]]) <= m
    assert len(active) <= sum(m//r for r in range(1,m+1))
    return len(active), rectangles


if __name__ == '__main__':
    histories = unit_histories = rectangles = 0
    for n in (4,8):
        edges = grid.network(n)
        for source in permutations(range(n)):
            histories += 1
            answer = check(source,edges)
            if answer is not None:
                unit_histories += 1
                rectangles += answer[1]
    print(dict(status='PASS',ordinary_histories=histories,
               unit_only_histories=unit_histories,
               actual_active_rectangles=rectangles))
