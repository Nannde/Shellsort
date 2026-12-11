"""Fresh independent Dijkstra and ordinary histories for all-valuation words."""
from heapq import heappop, heappush
from random import Random
from subprocess import check_output
import re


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
        index = rng.randrange(len(available))
        p = available.pop(index)
        x[p] = rank
        for s in (p+q, p+q+1):
            if s < n:
                degree[s] -= 1
                if degree[s] == 0:
                    available.append(s)
    return x


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def run():
    rng = Random(261018991)
    counts = dict(words=0, acquired=0, ordinary_histories=0,
                  ordinary_passes=0, ordinary_shifts=0)
    for policy in range(6):
        output = check_output(['./scratch-route-global-positive-unrestricted-greedy.exe',
                               '8', str(policy), '2'], text=True)
        for line in output.splitlines():
            q = int(re.search(r' q=(\d+)', line)[1])
            expected = int(re.search(r' c=(\d+)', line)[1])
            word = list(map(int, re.search(r' word=\[([^]]*)\]', line)[1].split(',')))
            coins = [q, q+1]
            w = apery(q, coins)
            for g in word:
                assert g < w[g % q]
                assert 2*g >= w[2*g % q] and 3*g >= w[3*g % q]
                predicted = [min(w[r], g+w[(r-g) % q]) for r in range(q)]
                coins.append(g)
                w = apery(q, coins)
                assert w == predicted
                counts['acquired'] += 1
            assert max(w)-q+1 == expected
            counts['words'] += 1
            if q > 32:
                continue
            for _ in range(2):
                x = source(q, 5*q*q+3, rng)
                for g in word:
                    assert held(x, 2*g) and held(x, 3*g)
                    moved = 0
                    for i in range(g, len(x)):
                        j, value = i, x[i]
                        while j >= g and x[j-g] > value:
                            x[j] = x[j-g]
                            j -= g
                            moved += 1
                        x[j] = value
                    assert moved <= len(x)//2
                    counts['ordinary_passes'] += 1
                    counts['ordinary_shifts'] += moved
                assert all(held(x, g) for g in range(max(1, expected), expected+q))
                counts['ordinary_histories'] += 1
    print(counts)


if __name__ == '__main__':
    run()
