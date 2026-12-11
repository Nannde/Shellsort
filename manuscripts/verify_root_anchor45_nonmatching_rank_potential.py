"""Independent physical marked-threshold verification of a nonmatching suffix.

No imported graph/map or optimization library. Supports arbitrary finite
input lengths via a fixed normalized count-state certificate.
"""
from collections import deque
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def normalize(a):
    return tuple(z-min(a) for z in a)


def admissible(a):
    return all(a[(r+5) % 4] <= a[r]+(r+5)//4 for r in range(4))


def binary_pass(sites, q):
    out = set()
    for r in range(q):
        count = sum(p % q == r for p in sites)
        out.update(r+q*j for j in range(count))
    return out


def physical_fee(a, color, word=(3, 2, 1)):
    sites = {r+4*j for r, count in enumerate(a) for j in range(count)}
    marker = color+4*a[color]
    total = 0
    stages = []
    for q in word:
        w = sum(p > marker and p % q == marker % q for p in sites)
        total += w
        stages.append(w)
        both = binary_pass(sites | {marker}, q)
        sites = binary_pass(sites, q)
        delta = both-sites
        assert len(delta) == 1 and sites <= both
        marker = next(iter(delta))
    return total, tuple(stages)


def insertion(x, word):
    a = list(x)
    total_w = total_c = 0
    rows = []
    for q in word:
        w = c = 0
        for i in range(q, len(x)):
            key, j = a[i], i
            while j >= q:
                c += 1
                if a[j-q] < key:
                    break
                a[j] = a[j-q]
                j -= q
                w += 1
            a[j] = key
        total_w += w
        total_c += c
        rows.append(w)
    return tuple(a), total_w, total_c, rows


def extensions(n):
    preds = [sum(1 << (i-q) for q in [4, 5] if i >= q) for i in range(n)]
    x = [0]*n
    def visit(mask, rank):
        if rank == n:
            yield tuple(x)
            return
        for i in range(n):
            if not mask >> i & 1 and preds[i] & mask == preds[i]:
                x[i] = rank
                yield from visit(mask | (1 << i), rank+1)
    yield from visit(0, 0)


def color_source(colors):
    counts = [0]*4
    assignments = {}
    for rank, color in enumerate(colors):
        pos = color+4*counts[color]
        assignments[pos] = rank
        counts[color] += 1
        assert admissible(counts)
    n = max(assignments)+1
    for pos in range(n):
        if pos not in assignments:
            assignments[pos] = len(assignments)
    x = tuple(assignments[pos] for pos in range(n))
    assert sorted(x) == list(range(n))
    assert all(x[i] < x[i+q] for q in [4, 5] for i in range(n-q))
    return x


def rank_fee(x):
    counts = [0]*4
    total = 0
    for pos in sorted(range(len(x)), key=lambda i: x[i]):
        color = pos % 4
        assert pos == color+4*counts[color]
        total += physical_fee(counts, color)[0]
        counts[color] += 1
        assert admissible(counts)
    return total


def main():
    root = Path(__file__).resolve().parent
    cert = json.loads((root/'scratch-root-anchor45-nonmatching-selected-certificate.json').read_text())
    assert (cert['k'], cert['p'], cert['word'], cert['exactGraphRate']) == (4, 5, [3, 2, 1], '7/5')
    states = {a for a in product(range(5), repeat=4) if min(a) == 0 and admissible(a)}
    h = {tuple(item['state']): 5*F(item['h']) for item in cert['potentials']}
    assert set(h) == states and len(states) == 56
    assert all(z.denominator == 1 for z in h.values())
    graph = {}
    edge_checks = translation_checks = 0
    for a in states:
        graph[a] = []
        for color in range(4):
            raw_b = list(a)
            raw_b[color] += 1
            if not admissible(raw_b):
                continue
            b = normalize(raw_b)
            w, rows = physical_fee(a, color)
            assert 5*w <= 7+h[b]-h[a]
            graph[a].append((b, color, w))
            edge_checks += 1
            for shift in [1, 2, 5, 17]:
                shifted = tuple(z+shift for z in a)
                assert physical_fee(shifted, color) == (w, rows)
                translation_checks += 1
    assert edge_checks == 140
    first_cert = json.loads((root/'scratch-root-anchor45-first-pass-certificate.json').read_text())
    assert first_cert['word'] == [3] and first_cert['exactGraphRate'] == '4/5'
    first_h = {tuple(item['state']): 5*F(item['h']) for item in first_cert['potentials']}
    assert set(first_h) == states and all(z.denominator == 1 for z in first_h.values())
    first_edges = 0
    for a in states:
        for b, color, _ in graph[a]:
            fee = physical_fee(a, color, (3,))[0]
            assert 5*fee <= 4+first_h[b]-first_h[a]
            first_edges += 1
    origin = (0, 0, 0, 0)
    for remainder in range(4):
        terminal = normalize(tuple(int(r < remainder) for r in range(4)))
        assert h[terminal] == h[origin]
        assert first_h[terminal] == first_h[origin]
    reachable = {origin}
    queue = deque([origin])
    parents = {origin: None}
    while queue:
        a = queue.popleft()
        for b, color, _ in graph[a]:
            if b not in reachable:
                reachable.add(b)
                queue.append(b)
                parents[b] = (a, color)
    assert reachable == states
    # Independently verify and decompose the exact circulation into one cycle.
    flow = {tuple(e['source']): e for e in cert['optimalFlow']}
    assert len(flow) == len(cert['optimalFlow']) == 20
    start = tuple(cert['optimalFlow'][0]['source'])
    cycle, cycle_fee = [], 0
    cycle_stage_fees = [0, 0, 0]
    a = start
    while not cycle or a != start:
        e = flow[a]
        b, color, w = tuple(e['target']), e['color'], e['fee']
        assert F(e['weight']) == F(1, 20)
        assert (b, color, w) in graph[a]
        for j, amount in enumerate(physical_fee(a, color)[1]):
            cycle_stage_fees[j] += amount
        cycle.append(color)
        cycle_fee += w
        a = b
        assert len(cycle) <= 20
    assert len(cycle) == 20 and cycle_fee == 28
    assert cycle_stage_fees == [16, 8, 4]
    assert all(cycle.count(r) == 5 for r in range(4))
    prefix = []
    a = start
    while parents[a] is not None:
        a, color = parents[a]
        prefix.append(color)
    prefix.reverse()
    assert prefix == [2]
    sources = []
    literal_checks = 0
    for repetitions in [1, 2, 3, 4, 5, 10, 20, 40, 100]:
        x = color_source(prefix+cycle*repetitions)
        n = len(x)
        out, w, c, fees = insertion(x, [3, 2, 1])
        assert out == tuple(range(n))
        assert rank_fee(x) == w
        assert n == 20*repetitions+3
        assert w == 28*repetitions+2
        assert c == 88*repetitions
        assert fees == [16*repetitions, 8*repetitions+1, 4*repetitions+1]
        assert 5*w <= 7*n
        sources.append(dict(repetitions=repetitions, n=n, moves=w,
                            comparisons=c, stageMoves=fees, numeratorDeficit=7*n-5*w))
        literal_checks += 3
    exhaustive = []
    for n in range(5, 12):
        count = worst = 0
        for x in extensions(n):
            out, w, c, fees = insertion(x, [3, 2, 1])
            assert out == tuple(range(n))
            assert rank_fee(x) == w
            assert 5*w <= 7*n
            assert c <= w+3*n-6
            worst = max(worst, w)
            count += 1
            literal_checks += 3
        exhaustive.append(dict(n=n, states=count, worstMoves=worst))
    # This domain includes genuine two-exchange insertions at the first pass.
    nonmatching = color_source(prefix+cycle)
    maximum_key_shift = 0
    a = list(nonmatching)
    for i in range(3, len(a)):
        key, j, shifts = a[i], i, 0
        while j >= 3 and a[j-3] > key:
            a[j] = a[j-3]
            j -= 3
            shifts += 1
        a[j] = key
        maximum_key_shift = max(maximum_key_shift, shifts)
    assert maximum_key_shift == 2
    scaled = []
    for d in [1, 2, 3, 5, 8, 16]:
        for repetitions in [1, 2, 5]:
            local = color_source(prefix+cycle*repetitions)
            length = len(local)
            x = [0]*(d*length)
            for r in range(d):
                for j, rank in enumerate(local):
                    x[r+d*j] = r*length+rank
            assert all(x[i] < x[i+q] for q in [4*d, 5*d] for i in range(len(x)-q))
            out, w, c, rows = insertion(x, [3*d, 2*d, d])
            assert all(out[i] < out[i+d] for i in range(len(x)-d))
            assert w == d*(28*repetitions+2) and c == d*88*repetitions
            assert 5*w <= 7*len(x) and 5*c <= 22*len(x)-30*d
            literal_checks += 3
            scaled.append(dict(d=d, repetitions=repetitions, n=len(x), moves=w, comparisons=c))
    result = dict(scope='UniformN conditional nonmatching suffix; no cheap entry or final optimum theorem.',
                  anchors=[4, 5], suffix=[3, 2, 1], states=56, edges=edge_checks,
                  translationChecks=translation_checks, denominator=5, numerator=7,
                  terminalCorrections=[0]*4, cycleColors=cycle, cycleFee=cycle_fee,
                  prefixColors=prefix, cycleStageFees=cycle_stage_fees, sources=sources,
                  exhaustiveStates=sum(row['states'] for row in exhaustive),
                  exhaustive=exhaustive, literalPassChecks=literal_checks,
                  maximumInsertionShiftWitness=maximum_key_shift,
                  firstPassEdgeChecks=first_edges, firstPassRate='4/5', scaledInstances=scaled)
    (root/'scratch-root-anchor45-nonmatching-rank-potential-audit.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'exhaustive'}))


if __name__ == '__main__':
    main()
