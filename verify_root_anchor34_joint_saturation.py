"""Exact audit of a uniform anchored same-input saturation family.

The theorem is analytic; small-N enumeration checks the two-pass optimum
and demonstrates how endpoint finite certificates can differ from bulk.
"""
from collections import Counter
from itertools import permutations
from pathlib import Path
import json


def insertion(x, q):
    a = list(x)
    w = c = 0
    for i in range(q, len(a)):
        key, j = a[i], i
        while j >= q:
            c += 1
            if a[j-q] < key:
                break
            a[j] = a[j-q]
            j -= q
            w += 1
        a[j] = key
    return tuple(a), w, c


def independent_cost(x, q):
    chains = [x[r::q] for r in range(min(q, len(x)))]
    w = sum(a > b for chain in chains for i, a in enumerate(chain) for b in chain[i+1:])
    r = sum(all(a < b for b in chain[:i]) for chain in chains for i, a in enumerate(chain) if i)
    return w, w+sum(max(0, len(chain)-1) for chain in chains)-r


def source(n):
    base = 4*(n//4)
    raw = [i+[-3, -1, 1, 3][i % 4] for i in range(base)]
    ranks = {a: i for i, a in enumerate(sorted(raw))}
    return tuple([ranks[a] for a in raw]+list(range(base, n)))


def extensions(n):
    pred = [sum(1 << (i-q) for q in [3, 4] if i >= q) for i in range(n)]
    x = [0]*n
    def visit(mask, rank):
        if rank == n:
            yield tuple(x)
            return
        for i in range(n):
            if not mask >> i & 1 and pred[i] & mask == pred[i]:
                x[i] = rank
                yield from visit(mask | (1 << i), rank+1)
    yield from visit(0, 0)


def main():
    family = []
    pass_checks = 0
    for n in list(range(8, 81))+[128, 255, 256, 511, 512, 1024, 4096]:
        x = source(n)
        assert sorted(x) == list(range(n))
        for q in [3, 4, 6, 7, 8, 9, 10, 11, 12]:
            if q >= n:
                continue
            y, w, c = insertion(x, q)
            assert y == x and w == 0
            assert (w, c) == independent_cost(x, q)
            pass_checks += 1
        base = 4*(n//4)
        y, w2, c2 = insertion(x, 2)
        final, w1, c1 = insertion(y, 1)
        assert final == tuple(range(n))
        assert (w2, c2) == independent_cost(x, 2)
        assert (w1, c1) == independent_cost(y, 1)
        assert w2 == base//2-2 and w1 == base//2-3
        assert w2+w1 == base-5 >= n-8
        assert c2+c1 == 3*n-(n-base)-8 >= 3*n-11
        pass_checks += 2
        if n in [8, 16, 32, 80, 128, 255, 512, 1024, 4096]:
            family.append(dict(n=n, base=base, w2=w2, w1=w1,
                               totalMoves=w2+w1, totalComparisons=c2+c1))
    enumerations = []
    for n in range(3, 15):
        count = maximum_w = maximum_c = 0
        histogram = Counter()
        first = None
        for x in extensions(n):
            count += 1
            assert all(x[i] < x[i+q] for q in [3, 4] for i in range(max(0, n-q)))
            inv2 = [(i, i+2) for i in range(n-2) if x[i] > x[i+2]]
            assert len({j for edge in inv2 for j in edge}) == 2*len(inv2)
            y, w2, c2 = insertion(x, 2)
            inv1 = [(i, i+1) for i in range(n-1) if y[i] > y[i+1]]
            assert len({j for edge in inv1 for j in edge}) == 2*len(inv1)
            z, w1, c1 = insertion(y, 1)
            assert z == tuple(range(n))
            assert (w2, c2) == independent_cost(x, 2)
            assert (w1, c1) == independent_cost(y, 1)
            assert w2+w1 <= n
            assert c2+c1 <= 3*n-3
            histogram[w2+w1] += 1
            if w2+w1 > maximum_w:
                maximum_w = w2+w1
                first = x
            maximum_c = max(maximum_c, c2+c1)
            pass_checks += 2
        # Independent full-permutation source-domain check for smaller n.
        if n <= 7:
            all_fixed = {x for x in permutations(range(n)) if
                         all(x[i] < x[i+q] for q in [3, 4] for i in range(max(0, n-q)))}
            assert all_fixed == set(extensions(n))
        enumerations.append(dict(n=n, states=count, worstMoves=maximum_w,
                                 worstComparisons=maximum_c, firstWorst=list(first) if first else None,
                                 histogram={str(k): histogram[k] for k in sorted(histogram)}))
    audit = dict(scope='Uniform anchored suffix saturation, not a new all-word optimum bound.',
                 anchors=[3, 4], suffix=[2, 1], family=family,
                 exactStates=sum(row['states'] for row in enumerations),
                 independentPassChecks=pass_checks, enumerations=enumerations)
    Path('scratch-root-anchor34-joint-saturation-audit.json').write_text(
        json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in audit.items() if k != 'enumerations'}))
    print(json.dumps([{k: v for k, v in row.items() if k != 'histogram'} for row in enumerations]))


if __name__ == '__main__':
    main()
