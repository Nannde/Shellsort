"""Independent shortest-path semigroups and literal ordinary sparse histories."""
from heapq import heappop, heappush
from random import Random
from subprocess import check_output
import re


def apery(q, coins):
    dist = [10**30]*q
    dist[0] = 0
    queue = [(0, 0)]
    while queue:
        value, residue = heappop(queue)
        if value != dist[residue]:
            continue
        for g in coins:
            nxt = (residue+g) % q
            if value+g < dist[nxt]:
                dist[nxt] = value+g
                heappush(queue, (value+g, nxt))
    return dist


def entry(q, n, rng):
    todo = [int(p >= q)+int(p >= q+1) for p in range(n)]
    ready = list(range(min(q, n)))
    x = [-1]*n
    for rank in range(n):
        j = rng.randrange(len(ready))
        p = ready[j]
        ready[j] = ready[-1]
        ready.pop()
        x[p] = rank
        for t in (p+q, p+q+1):
            if t < n:
                todo[t] -= 1
                if not todo[t]:
                    ready.append(t)
    return x


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def insertion(x, g):
    count = 0
    for i in range(g, len(x)):
        a, j = x[i], i
        while j >= g and x[j-g] > a:
            x[j] = x[j-g]
            j -= g
            count += 1
        x[j] = a
    return count


def run():
    rng = Random(261018)
    stats = dict(words=0, actual_acquisitions=0, histories=0,
                 ordinary_passes=0, ordinary_moves=0, coupled_updates=0)
    for J in range(2, 9):
        q = 2**J
        for A, policy in [(A, 0) for A in (0.5, 1, 2, 4)]+(
                [(2, policy) for policy in range(1, 5)] if J <= 6 else []):
            output = check_output(['./scratch-route-global-positive-sparse-node.exe',
                                   str(J), '2', str(A), str(J), 'word', str(policy)], text=True)
            word = tuple(map(int, re.search(r'word=([0-9,]+)', output)[1].strip(',').split(',')))
            expected = int(re.search(r' c=(\d+)', output)[1])
            coins = [q, q+1]
            w = apery(q, coins)
            for g in word:
                assert g < w[g % q]
                assert all(t*g >= w[t*g % q] for t in (2, 3))
                if g % 2:
                    e, R = q//2, q+1
                    a = [w[2*r]//2 for r in range(e)]
                    b = [(w[2*r+1]-R)//2 for r in range(e)]
                    h = (g-R)//2
                    aa = [min(a[r], R+h+b[(r-R-h) % e]) for r in range(e)]
                    bb = [min(b[r], h+a[(r-h) % e]) for r in range(e)]
                coins.append(g)
                w = apery(q, coins)
                if g % 2:
                    assert aa == [w[2*r]//2 for r in range(e)]
                    assert bb == [(w[2*r+1]-R)//2 for r in range(e)]
                    discrepancy = sum(x-y for x, y in zip(aa, bb))
                    assert discrepancy % e == 0 and 0 <= discrepancy//e <= R
                    stats['coupled_updates'] += 1
                stats['actual_acquisitions'] += 1
            assert max(w)-q+1 == expected
            stats['words'] += 1
            if J > 5:
                continue
            for _ in range(3):
                x = entry(q, 6*q*q+7, rng)
                assert held(x, q) and held(x, q+1)
                for g in word:
                    assert held(x, 2*g) and held(x, 3*g)
                    fee = insertion(x, g)
                    assert fee <= len(x)//2
                    stats['ordinary_moves'] += fee
                    stats['ordinary_passes'] += 1
                assert all(held(x, g) for g in range(expected, expected+q) if g)
                stats['histories'] += 1
    print(stats)


if __name__ == '__main__':
    run()
