"""Fresh Dijkstra vs bounded generator degree for CD2--4, general m."""
from heapq import heappop, heappush
from math import comb
from random import Random


def apery(q, coins):
    w = [10**30]*q
    w[0] = 0
    todo = [(0, 0)]
    while todo:
        value, r = heappop(todo)
        if value != w[r]:
            continue
        for g in coins:
            v, s = value+g, (r+g) % q
            if v < w[s]:
                w[s] = v
                heappush(todo, (v, s))
    return w


def bounded(q, R, acquired, degree):
    best = [r*R for r in range(q)]
    for _ in range(degree):
        old = best
        best = [min([old[r]]+[g+old[(r-g) % q] for g in acquired])
                for r in range(q)]
    return best


def run():
    rng = Random(261018672)
    histories = updates = matching = nonmatching = 0
    for q in range(2, 29):
        R = q+1
        for m in (2, 3, 4, 5):
            for trial in range(3):
                current, acquired = [r*R for r in range(q)], []
                histories += 1
                for _ in range(2*q):
                    C = max(current)-q+1
                    if C == 0:
                        break
                    K = (C+m-1)//m
                    candidates = [K+(r-K) % q for r in range(q)]
                    candidates = [g for g in candidates if g < current[g % q]]
                    if not candidates:
                        break
                    g = rng.choice(candidates)
                    fundamental = 2*g >= current[2*g % q] and 3*g >= current[3*g % q]
                    matching += fundamental
                    nonmatching += not fundamental
                    acquired.append(g)
                    current = apery(q, [q, R]+acquired)
                    assert current == bounded(q, R, acquired, m-1)
                    Cstar = max(current)-q+1
                    M = comb(len(acquired)+m-1, m-1)
                    assert M*((Cstar+q-1)//R+1) >= q
                    assert Cstar >= R*((q+M-1)//M-1)-q+1
                    updates += 1
    print(dict(histories=histories, actual_extensions=updates,
               fundamental=matching, unrestricted=nonmatching,
               bounded_degree_exact=True, conductor_bounds=True))


if __name__ == '__main__':
    run()
