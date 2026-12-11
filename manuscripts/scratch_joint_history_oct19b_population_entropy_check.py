"""Fresh literal digital-phase population entropy check; no frozen artifacts."""
from collections import Counter, defaultdict
from math import gcd, log
from random import Random


def sort_gap(a, g):
    moves = []
    touched = set()
    matching = True
    for p in range(g, len(a)):
        while p >= g and a[p-g] > a[p]:
            moves.append((a[p-g], a[p]))
            matching &= p not in touched and p-g not in touched
            touched.update((p, p-g))
            a[p-g], a[p] = a[p], a[p-g]
            p -= g
    return moves, matching


def smooth(m):
    out = set()
    x = 1
    while x < m:
        y = x
        while y < m:
            out.add(y)
            y *= 3
        x *= 2
    return sorted(out, reverse=True)


def entropy(counts):
    d = sum(counts)
    return d*log(d)-sum(k*log(k) for k in counts) if d else 0.


def phase(B, t, rows, seed):
    rng = Random(seed)
    K = B**t
    n = K*rows
    a = list(range(n))
    rng.shuffle(a)
    f0 = sum(abs(p-v) for p, v in enumerate(a))
    m = max(2, (f0+n*K-1)//(n*K))
    hs = smooth(m)
    intervals = [(0, n)]
    for _ in range(35):
        lo = rng.randrange(n)
        intervals.append((lo, rng.randrange(lo+1, n+1)))
    ledger = {I: [0., 0., 0, 0, 0] for I in intervals}
    for j in range(t):
        base = B**j
        c = rng.choice([c for c in range(1, K//base) if gcd(c, B) == 1])
        g = K+base*c
        before = a[:]
        inside = []
        for h in hs:
            moves, matching = sort_gap(a, h*g)
            if 3*h < m:
                assert matching
                inside.extend(moves)
        reference = before[:]
        sort_gap(reference, g)
        assert a == reference
        for (lo, hi), totals in ledger.items():
            d = hi-lo
            old = Counter(p % base for p, v in enumerate(before) if lo <= v < hi)
            new = Counter(p % (base*B) for p, v in enumerate(a) if lo <= v < hi)
            reduced = Counter()
            for r, k in new.items():
                reduced[r % base] += k
            assert old == reduced
            gain = sum(k*log(k) for k in old.values())-sum(k*log(k) for k in new.values())
            groups = defaultdict(Counter)
            for p, v in enumerate(a):
                if lo <= v < hi:
                    groups[p % g][p % (base*B)] += 1
            service = 0.
            for child in groups.values():
                k = sum(child.values())
                assert max(child.values())-min(child.values()) <= 1
                if k <= B:
                    assert len(child) == k
                else:
                    assert len(child) == B
                hgroup = entropy(child.values())
                assert hgroup+1e-8 >= 0.5*k*log(min(k, B))
                service += hgroup
                totals[2] += k >= 2
                totals[3] += k > B
                totals[4] += k if k >= 2 else 0
            assert gain+1e-8 >= service
            totals[0] += gain
            totals[1] += service
            actual = sum(lo <= x < hi and lo <= y < hi for x, y in inside)
            assert actual <= len(hs)*sum(sum(ch.values()) for ch in groups.values()
                                         if sum(ch.values()) >= 2)/2
            assert totals[1] <= d*log(d)+1e-8
    for (lo, hi), totals in ledger.items():
        d = hi-lo
        assert totals[4]*log(2)/2 <= d*log(d)+1e-8
    return (len(ledger), sum(z[2] for z in ledger.values()),
            sum(z[3] for z in ledger.values()))


if __name__ == '__main__':
    histories = intervals = groups = overfull = 0
    for B, t, rows in ((2, 4, 12), (3, 3, 9), (4, 3, 10), (8, 2, 20), (8, 3, 2)):
        for seed in range(20):
            z, k, o = phase(B, t, rows, seed+89173)
            histories += 1
            intervals += z
            groups += k
            overfull += o
    print({'actual_histories': histories, 'original_intervals': intervals,
           'nontrivial_groups': groups, 'overfull_groups_without_resets': overfull,
           'population_entropy_and_matching_service': True})
