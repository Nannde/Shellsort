"""Independent exact finite k-way transducer and calibration audit."""
from collections import Counter
from itertools import combinations, product
from math import gcd
from pathlib import Path
import hashlib
import json
import random


def count_interval(lo, hi, residue, modulus):
    if hi < lo:
        return 0
    return (hi-residue)//modulus - (lo-1-residue)//modulus


def congruence(multiplier, target, modulus):
    g = gcd(multiplier, modulus)
    if target % g:
        return None
    mod = modulus//g
    return (0 if mod == 1 else (target//g)*pow(multiplier//g, -1, mod) % mod), mod


def transition(a, q):
    k = len(a)
    c = [0]*q
    for s in range(q):
        for r, amount in enumerate(a):
            solution = congruence(k, s-r, q)
            if solution is not None:
                residue, mod = solution
                c[s] += count_interval(0, amount-1, residue, mod)
    out = [0]*k
    for r in range(k):
        for s, amount in enumerate(c):
            solution = congruence(q, r-s, k)
            if solution is not None:
                residue, mod = solution
                out[r] += count_interval(0, amount-1, residue, mod)
    assert sum(out) == sum(a)
    return tuple(out)


def action(a, r, q):
    k = len(a)
    p = r+k*a[r]
    moves = 0
    failed = 0
    for t, amount in enumerate(a):
        solution = congruence(k, p-t, q)
        if solution is None:
            continue
        residue, mod = solution
        moves += count_interval(max(0, (p-t)//k+1), amount-1, residue, mod)
        if count_interval(0, min(amount-1, (p-t-1)//k), residue, mod):
            failed = 1
    return moves, moves+failed


def trace(a, r, word):
    a = tuple(a)
    w = c = 0
    for q in word:
        sw, sc = action(a, r, q)
        w += sw
        c += sc
        larger = list(a)
        larger[r] += 1
        b = transition(a, q)
        bp = transition(tuple(larger), q)
        delta = tuple(y-x for x, y in zip(b, bp))
        assert sum(delta) == 1 and delta.count(1) == 1 and all(d in (0, 1) for d in delta)
        r = delta.index(1)
        a = b
    return w, c, r


def insertion(x, word):
    y = list(x)
    w = c = 0
    for q in word:
        for i in range(q, len(y)):
            v = y[i]
            j = i
            while j >= q:
                c += 1
                if y[j-q] < v:
                    break
                y[j] = y[j-q]
                j -= q
                w += 1
            y[j] = v
    return tuple(y), w, c


def capacity(n, k):
    return tuple(len(range(r, n, k)) for r in range(k))


def colors_to_array(colors, k):
    a = [0]*k
    x = [None]*len(colors)
    for rank, r in enumerate(colors):
        x[r+k*a[r]] = rank
        a[r] += 1
    assert None not in x
    return tuple(x)


def allocations(n, k):
    caps = capacity(n, k)
    def visit(a, colors):
        if len(colors) == n:
            yield colors_to_array(colors, k)
            return
        for r in range(k):
            if a[r] < caps[r]:
                b = list(a)
                b[r] += 1
                yield from visit(tuple(b), colors+(r,))
    yield from visit((0,)*k, ())


def colorword(x, k):
    return tuple(p % k for _, p in sorted((v, p) for p, v in enumerate(x)))


def direct_rank_cost(x, rank, q):
    p = x.index(rank)
    smaller = [i for i, v in enumerate(x) if v < rank and (i-p) % q == 0]
    w = sum(i > p for i in smaller)
    return w, w+int(any(i < p for i in smaller))


def partition(n, k, word):
    caps = capacity(n, k)
    levels = {(0,)*k: Counter({(0, 0): 1})}
    for _ in range(n):
        next_level = {}
        for a, poly in levels.items():
            for r in range(k):
                if a[r] == caps[r]:
                    continue
                b = list(a)
                b[r] += 1
                dw, dc, _ = trace(a, r, word)
                target = next_level.setdefault(tuple(b), Counter())
                for (w, c), count in poly.items():
                    target[w+dw, c+dc] += count
        levels = next_level
    return levels[caps]


def main():
    counts = Counter()
    rng = random.Random(20261011)
    for n in range(1, 8):
        for k in range(1, min(n, 4)+1):
            for x in allocations(n, k):
                for q in range(1, n+2):
                    y, w, c = insertion(x, (q,))
                    assert all(y[i] < y[i+k] for i in range(n-k))
                    colors = colorword(x, k)
                    outcolors = colorword(y, k)
                    a = [0]*k
                    sw = sc = 0
                    for rank, r in enumerate(colors):
                        assert transition(tuple(a), q) == tuple(sum(outcolors[t] == j for t in range(rank)) for j in range(k))
                        dw, dc, out_r = trace(a, r, (q,))
                        assert (dw, dc) == direct_rank_cost(x, rank, q)
                        assert out_r == outcolors[rank]
                        sw += dw
                        sc += dc
                        a[r] += 1
                        counts['rank_checks'] += 1
                    assert transition(tuple(a), q) == capacity(n, k)
                    assert (sw, sc) == (w, c)
                    counts['complete_passes'] += 1
    for n in range(2, 8):
        for k in range(1, min(n, 4)+1):
            for word in ((3, 2, 1), (2, 5, 3, 1), (4, 3, 2), (2, 4, 2, 1)):
                actual = Counter()
                for x in allocations(n, k):
                    y, w, c = insertion(x, word)
                    colors = colorword(x, k)
                    outcolors = colorword(y, k)
                    a = [0]*k
                    sw = sc = 0
                    for rank, r in enumerate(colors):
                        dw, dc, out_r = trace(a, r, word)
                        assert out_r == outcolors[rank]
                        sw += dw
                        sc += dc
                        a[r] += 1
                    assert (sw, sc) == (w, c)
                    actual[w, c] += 1
                    counts['whole_word_runs'] += 1
                assert partition(n, k, word) == actual
                counts['joint_partition_cases'] += 1
    for _ in range(1000):
        k = rng.randrange(1, 14)
        a = tuple(rng.randrange(0, 15) for _ in range(k))
        r = rng.randrange(k)
        q = rng.randrange(1, 30)
        shifted = tuple(v+1 for v in a)
        assert transition(shifted, q) == tuple(v+1 for v in transition(a, q))
        assert action(a, r, q)[0] == action(shifted, r, q)[0]
        counts['translation_checks'] += 1
    examples = []
    for k in range(3, 42, 2):
        r = (k-1)//2
        for m in (2*r, 4*r, 8*r):
            x = colors_to_array((1,)*r+(0, 1)*(m-r)+(0,)*r, 2)
            assert all(x[i] < x[i+k] for i in range(len(x)-k))
            _, w, _ = insertion(x, (1,))
            assert w == r*(r+1)//2+(m-r)*r
            counts['two_k_calibrations'] += 1
            if k in (3, 9, 41) and m == 4*r:
                examples.append(dict(k=k, n=2*m, moves=w))
    for k in range(8, 41):
        for n in (2*k*k, 3*k*k+1):
            keys = [(n+1)*(i-(k+1)*(i % k))+i for i in range(n)]
            ranks = {v:r for r, v in enumerate(sorted(keys))}
            x = tuple(ranks[v] for v in keys)
            assert all(x[i] < x[i+k] for i in range(n-k))
            assert all(x[i] < x[i+k+1] for i in range(n-k-1))
            _, w, _ = insertion(x, (k-1,))
            assert 512*w >= n*k
            counts['sawtooth_calibrations'] += 1
            if k in (8, 16, 32) and n == 2*k*k:
                examples.append(dict(k=k, n=n, q=k-1, moves=w, ratio=w/(n*k)))
    # Finite exponent bookkeeping illustrates the conditional recurrence,
    # without substituting it for an actual merger-word upper bound.
    recurrence = []
    for h in (64, 256, 1024, 4096):
        z = h
        upper_proxy = 0.0
        layers = 0
        while z >= 8:
            import math
            upper_proxy += z/math.log(z)
            z -= max(1, int(math.log2(z)))
            layers += 1
        recurrence.append(dict(h=h, layers=layers, assumed_normalized_cost=upper_proxy,
                               normalized_target=h*h/(math.log(h)**2)))
    names = ['scratch-agent-k-way-rank-count-61.md', 'verify_agent_k_way_rank_count_61.py']
    out = dict(status='PASS', checks=dict(counts), calibration_examples=examples,
               conditional_recurrence_only=recurrence,
               scope='Exact finite interface and analytic even-arity window; no merger upper construction.',
               hashes={name: hashlib.sha256(Path(name).read_bytes()).hexdigest() for name in names})
    Path('scratch-agent-k-way-rank-count-audit-61.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out))


if __name__ == '__main__':
    main()
