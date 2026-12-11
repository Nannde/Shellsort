"""Independent actual ordinary CRT fold word, without a cheap-fold claim."""
from heapq import heappop, heappush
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


def source(q, n, rng):
    degree = [int(i>=q)+int(i>=q+1) for i in range(n)]
    available = list(range(min(q, n)))
    x = [-1]*n
    for rank in range(n):
        j = rng.randrange(len(available))
        p = available[j]
        available[j] = available[-1]
        available.pop()
        x[p] = rank
        for s in (p+q, p+q+1):
            if s < n:
                degree[s] -= 1
                if degree[s] == 0:
                    available.append(s)
    return x


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def fold(p, R):
    base = 3 if p == 2 else 2
    h = 1
    while h < (p-1)*(R-1):
        h *= base
    result = []
    while h:
        result.append(h)
        h //= base
    return base, result


def run():
    rng = Random(261018472)
    totals = dict(semigroups=0, histories=0, digits=0, passes=0, moves=0)
    for primes in ((2, 3), (2, 3, 5), (2, 3, 5, 7)):
        q = 1
        for p in primes:
            q *= p
        R = q+1
        digit_gaps = [q//p for p in primes]
        expected = q*(len(primes)-1)-sum(digit_gaps)+1
        actual = apery(q, [q]+digit_gaps)
        assert max(actual)-q+1 == expected
        totals['semigroups'] += 1
        n = 4*q*q+3 if q <= 30 else 12*q+3
        for trial in range(2):
            x = source(q, n, rng)
            already = [q, R]
            P = 1
            for p, g in zip(primes, digit_gaps):
                base, multipliers = fold(p, R)
                for h in multipliers:
                    gap = g*h
                    assert held(x, p*gap) and held(x, base*gap)
                    moved = 0
                    for i in range(gap, len(x)):
                        j, value = i, x[i]
                        while j >= gap and x[j-gap] > value:
                            x[j] = x[j-gap]
                            j -= gap
                            moved += 1
                        x[j] = value
                    arity = 1 if p == 2 else (p-1)//2
                    assert moved <= len(x)*arity
                    totals['passes'] += 1
                    totals['moves'] += moved
                assert held(x, g)
                assert all(held(x, a) for a in already)
                already.append(g)
                totals['digits'] += 1
                P *= p
            assert all(held(x, h) for h in range(expected, expected+q))
            totals['histories'] += 1
    print(totals)


if __name__ == '__main__':
    run()
