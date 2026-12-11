"""Literal finite ordinary replay of the new ternary static family.

Uses no normalized-state graph, registered optimizer, or old verifier.
Finite checks are implementation diagnostics, not an all-size fee bound.
"""
from importlib.util import spec_from_file_location, module_from_spec
from random import Random


def module(name, path):
    s = spec_from_file_location(name, path)
    m = module_from_spec(s)
    s.loader.exec_module(m)
    return m


T = module('T', 'scratch-route-global-word-continuation-ternary-window.py')


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def pass_insertion(x, g):
    moves = 0
    for i in range(g, len(x)):
        key = x[i]
        j = i
        while j >= g and x[j-g] > key:
            x[j] = x[j-g]
            j -= g
            moves += 1
        x[j] = key
    return moves


def random_entry(q, n, rng):
    remaining = [int(i >= q)+int(i >= q+1) for i in range(n)]
    available = list(range(min(q, n)))
    x = [-1]*n
    for rank in range(n):
        j = rng.randrange(len(available))
        p = available[j]
        available[j] = available[-1]
        available.pop()
        x[p] = rank
        for target in (p+q, p+q+1):
            if target < n:
                remaining[target] -= 1
                if remaining[target] == 0:
                    available.append(target)
    return x


def run():
    rng = Random(261017)
    counts = dict(histories=0, passes=0, moves=0, nonvacuous=0)
    for q in (3, 9, 27):
        n = 8*q*q+5
        sources = [random_entry(q, n, rng) for _ in range(5)]
        raw = [-(q-1)*(i % q)+(i//q)*q for i in range(n)]
        ranks = {v: j for j, v in enumerate(sorted(raw))}
        sources.append([ranks[v] for v in raw])
        for orientation in ('reflected', 'asc', 'desc'):
            compiled = T.build(q, q+1, orientation)
            for initial in sources:
                x = initial[:]
                assert held(x, q) and held(x, q+1)
                for g in compiled['word']:
                    assert held(x, 2*g) and held(x, 3*g)
                    fee = pass_insertion(x, g)
                    assert fee <= n//2
                    assert held(x, g) and held(x, q) and held(x, q+1)
                    counts['passes'] += 1
                    counts['moves'] += fee
                    counts['nonvacuous'] += int(g < n)
                c = compiled['conductor']
                assert all(held(x, g) for g in range(c, c+q))
                counts['histories'] += 1
    print(counts)


if __name__ == '__main__':
    run()
