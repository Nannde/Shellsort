"""Independent finite exact kinetic activation and actual complete-pass audit."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from collections import Counter
import json


def original(K, E, n):
    q = 1 << K
    return [i+q*sum((1-2*((i % q >> j) & 1))*E[j] for j in range(K)) for i in range(n)]


def history(K, E, n, word):
    v = original(K, E, n)
    ids = list(range(n))
    out = [(tuple(v), tuple(ids))]
    stats = Counter()
    for g in word:
        stats['scans'] += max(0, n-g)
        for root in range(g, n):
            x, key = v[root], ids[root]
            p = root
            while p >= g:
                stats['comparisons'] += 1
                if v[p-g] <= x:
                    break
                v[p], ids[p] = v[p-g], ids[p-g]
                p -= g
                stats['moves'] += 1
            v[p], ids[p] = x, key
        out.append((tuple(v), tuple(ids)))
    return out, stats


def line(K, E, j, ell, n, word):
    q = 1 << K
    a, b = F(E[j]), F(E[j]+(1 << ell))
    base = list(E)
    base[j] = 0
    v = original(K, base, n)
    slope = [q*(1-2*((i % q >> j) & 1)) for i in range(n)]
    ties = {}
    for p in range(n):
        for r in range(p+1, n):
            if slope[p] != slope[r]:
                u = F(v[r]-v[p], slope[p]-slope[r])
                if a < u < b:
                    ties.setdefault(u, []).append((p, r))
    critical = sorted(ties)
    cuts = [a]+critical+[b]
    cells = []
    for left, right in zip(cuts, cuts[1:]):
        ee = list(E)
        ee[j] = (left+right)/2
        cells.append(history(K, ee, n, word)[0])
    endpoints = []
    stats = Counter()
    for s in (a, b):
        ee = list(E)
        ee[j] = s
        h, counts = history(K, ee, n, word)
        endpoints.append(h)
        stats.update(counts)
    prev_active = set()
    pass_budget = [F() for _ in word]
    checkpoints = 0
    activation_tests = 0
    inversion_field_checks = 0
    for t in range(len(word)+1):
        active = set()
        for k, u in enumerate(critical):
            leftids, rightids = cells[k][t][1], cells[k+1][t][1]
            pl = {key: site for site, key in enumerate(leftids)}
            pr = {key: site for site, key in enumerate(rightids)}
            for p, r in ties[u]:
                same = pl[p] == pr[p] and pl[r] == pr[r]
                switched = pl[p] == pr[r] and pl[r] == pr[p]
                assert same or switched
                token = (u, p, r)
                if switched:
                    active.add(token)
                activation_tests += 1
                if t:
                    was = token in prev_active
                    entryids = cells[k][t-1][1]
                    entrypos = {key: site for site, key in enumerate(entryids)}
                    share = (entrypos[p]-entrypos[r]) % word[t-1] == 0
                    assert switched == (was or share)
        assert prev_active <= active
        if t:
            new = active-prev_active
            g = word[t-1]
            for k, u in enumerate(critical):
                left = cells[k][t-1][0]
                right = cells[k+1][t-1][0]
                vector_jump = sum((left[p] > left[r]) != (right[p] > right[r])
                                  for p in range(n) for r in range(p+g, n, g))
                assert vector_jump == sum(token[0] == u for token in new)
                inversion_field_checks += 1
            budget = 4*q*sum((min(u-a, b-u) for u, p, r in new), F())
            pass_budget[t-1] = budget
            before = sum(abs(x-y) for x, y in zip(endpoints[0][t-1][0], endpoints[1][t-1][0]))
            after = sum(abs(x-y) for x, y in zip(endpoints[0][t][0], endpoints[1][t][0]))
            assert 0 <= before-after <= budget
            checkpoints += 1
        prev_active = active
    assert endpoints[0][-1][0] == tuple(sorted(endpoints[0][0][0]))
    assert endpoints[1][-1][0] == tuple(sorted(endpoints[1][0][0]))
    # Every interior source tie is activated after true final gap one.
    assert len(prev_active) == sum(map(len, ties.values()))
    return dict(lines=1, critical_parameters=len(critical), critical_pairs=sum(map(len, ties.values())),
                activation_tests=activation_tests, pass_checkpoints=checkpoints,
                inversion_field_checks=inversion_field_checks, **stats)


def main():
    stats = Counter()
    laws = []
    for K in (2, 3):
        q = 1 << K
        n = 3*q+1
        word = [2*q-1, q+2, 3, q+1, 2, q+2, 1]
        params = list(product(*(range(1 << (K-j-1)) for j in range(K))))
        local = Counter()
        for E in params:
            for j in range(K):
                for ell in range(K-j-1):
                    if not ((E[j] >> ell) & 1):
                        local.update(line(K, E, j, ell, n, word))
        laws.append(dict(K=K, n=n, word=word, **local))
        stats.update(local)
    K, n = 4, 33
    word = [29, 18, 7, 25, 5, 18, 3, 2, 1]
    local = line(K, (0, 0, 0, 0), 0, 2, n, word)
    laws.append(dict(K=K, n=n, word=word, scope='One additional long bit segment at K4', **local))
    stats.update(local)
    out = dict(scope='Finite exact interpolation and endpoint tests only; declared CB asymptotic boundary length is not replaced.', totals=dict(stats), laws=laws)
    Path('scratch-agent-oct27b-lower-kinetic-activation-audit.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
    print(json.dumps(out))


if __name__ == '__main__':
    main()
