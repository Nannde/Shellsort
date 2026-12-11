"""Independent ordinary executions for the joint-pattern boundary."""
from pathlib import Path
from random import Random
import json


def sortpass(x, g):
    W = C = 0
    for i in range(g, len(x)):
        key, j = x[i], i
        while j >= g:
            C += 1
            if x[j-g] < key:
                break
            x[j] = x[j-g]
            W += 1
            j -= g
        x[j] = key
    return W, C, max(0, len(x)-g)


def held(x, g):
    return all(x[i] < x[i+g] for i in range(max(0, len(x)-g)))


def main():
    rng = Random(27102754)
    rows = []
    for K in range(2, 9):
        q, r = 1 << K, K.bit_length()
        d, D = 1 << r, q*q
        signs = [[1-2*((a & s).bit_count() & 1) for s in range(d)]
                 for a in range(1, K+1)]
        assert all(sum(c) == 0 for c in signs)
        assert all(sum(x*y for x, y in zip(signs[a], signs[b])) == 0
                   for a in range(K) for b in range(a))
        gaps = set()
        for a in range(r):
            g = 1 << a
            while g < 2*D:
                gaps.add(g)
                g *= 3
        word = sorted(gaps, reverse=True)
        stats = dict(K=K, period=d, joint_patterns=len(set(zip(*signs))),
                     passes=len(word), histories=0, moves=0, comparisons=0,
                     scans=0, parent_checks=0)
        for mode in range(3):
            E = [(1 << (K-j-1))-1 if mode == 0 else rng.randrange(1 << (K-j-1))
                 for j in range(K)]
            n = 2*D+3 if K <= 5 else 5*q+7
            raw = [i+q*sum(signs[j][i % d]*E[j] for j in range(K)) for i in range(n)]
            assert len(set(raw)) == n
            ranks = {key: rank for rank, key in enumerate(sorted(raw))}
            x = [ranks[key] for key in raw]
            assert held(x, d)
            for g in word:
                assert held(x, 2*g) and held(x, 3*g)
                stats['parent_checks'] += 2
                W, C, scans = sortpass(x, g)
                assert W <= n//2 and C <= W+scans and W+C+scans <= 3*n
                stats['moves'] += W
                stats['comparisons'] += C
                stats['scans'] += scans
            assert x == list(range(n))
            stats['histories'] += 1
        rows.append(stats)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(
        scope='Reduced ordinary inputs check the all-size OB proof; not declared CB-bank audits.',
        rows=rows), indent=2))
    print(json.dumps(rows))


if __name__ == '__main__':
    main()
