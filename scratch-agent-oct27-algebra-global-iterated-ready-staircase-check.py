"""New exact IR arithmetic and literal insertion check; no old imports."""
from bisect import bisect_right
from fractions import Fraction
from heapq import heappop, heappush
from pathlib import Path
from random import Random
import json


def jumps(k):
    if k == 0:
        return []
    old = jumps(k-1)
    following = [( (t+period)/2, (value+period)/2)
                 for period in (0, 1) for t, value in old]
    following += [(Fraction(1, 2), Fraction(1, 2)-Fraction(1, 2*3**k)),
                  (Fraction(1, 2)+Fraction(1, 2*3**k), Fraction(1, 2))]
    following.sort()
    assert len(following) == 2**(k+1)-2
    assert len({t for t, value in following}) == len(following)
    return following


def envelope(k, t):
    candidates = []
    for a in range(k+1):
        m = 2**a * 3**(k-a)
        value = t*m
        candidates.append(Fraction(value.numerator//value.denominator, m))
    return min(candidates)


def exact_apery(H, k):
    result = []
    for r in range(H):
        value = (H+1)*envelope(k, Fraction(r, H))
        result.append((H+1)*r - H*(value.numerator//value.denominator))
    return result


def dijkstra(H, generators):
    infinity = 1 + H*max(generators)
    w = [infinity]*H
    w[0] = 0
    queue = [(0, 0)]
    while queue:
        value, residue = heappop(queue)
        if value != w[residue]:
            continue
        for g in generators:
            following = value+g
            s = following % H
            if following < w[s]:
                w[s] = following
                heappush(queue, (following, s))
    return w


def physical_pass(array, gap):
    moves = comparisons = scans = 0
    successes = [0]*len(array)
    for i in range(gap, len(array)):
        scans += 1
        at = i
        while at >= gap:
            comparisons += 1
            if array[at-gap] <= array[at]:
                break
            left, right = array[at-gap], array[at]
            successes[left] += 1
            successes[right] += 1
            array[at-gap], array[at] = right, left
            moves += 1
            at -= gap
    return moves, comparisons, scans, max(successes, default=0)


def is_held(array, gap):
    return all(array[i] <= array[i+gap] for i in range(max(0, len(array)-gap)))


def main():
    counts = dict(staircase_points=0, exact_layers=0, parent_checks=0,
                  executed_passes=0, literal_inputs=0, literal_passes=0,
                  literal_moves=0, literal_comparisons=0, literal_scans=0,
                  separately_paid_entry_total=0)
    for k in range(8):
        staircase = jumps(k)
        positions = [t for t, value in staircase]
        values = [Fraction(0)] + [value for t, value in staircase]
        breakpoints = sorted({Fraction(i, 2**a*3**(k-a))
                              for a in range(k+1)
                              for i in range(2**a*3**(k-a)+1)})
        probes = breakpoints[:-1] + [(a+b)/2 for a, b in zip(breakpoints, breakpoints[1:])]
        for t in probes:
            assert values[bisect_right(positions, t)] == envelope(k, t), (k, t)
            counts['staircase_points'] += 1
    rng = Random(271027)
    records = []
    for h in range(2, 11):
        H = 1 << h
        generators = [H, H+1]
        w = dijkstra(H, generators)
        word = []
        for k in range(1, 5):
            expected = exact_apery(H, k)
            residues = sorted({(H*t.numerator+t.denominator-1)//t.denominator
                               for t, value in jumps(k)
                               if (H*t.numerator+t.denominator-1)//t.denominator < H})
            layer_start = len(word)
            for r in residues:
                g = expected[r]
                if g >= w[r]:
                    continue
                assert 2*g >= w[2*g % H] and 3*g >= w[3*g % H]
                counts['parent_checks'] += 2
                generators.append(g)
                w = dijkstra(H, generators)
                word.append(g)
                counts['executed_passes'] += 1
            assert w == expected, (h, k)
            C = max(w)-H+1
            assert C <= (H*(H-1)+2**k-1)//2**k
            assert len(word) <= 2**(k+2)-2*k-4
            counts['exact_layers'] += 1
            records.append(dict(h=h, layer=k, actual_layer_passes=len(word)-layer_start,
                                total_passes=len(word), conductor=C))
            if h <= 7:
                n = 3*H+7
                array = list(range(n))
                rng.shuffle(array)
                for g in (H, H+1):
                    fees = physical_pass(array, g)
                    counts['separately_paid_entry_total'] += sum(fees[:3])
                for g in word:
                    assert is_held(array, 2*g) and is_held(array, 3*g)
                    moves, comparisons, scans, max_touch = physical_pass(array, g)
                    assert max_touch <= 1 and moves <= n//2
                    assert moves+comparisons+scans <= 3*n
                    counts['literal_passes'] += 1
                    counts['literal_moves'] += moves
                    counts['literal_comparisons'] += comparisons
                    counts['literal_scans'] += scans
                assert max(abs(i-key) for i, key in enumerate(array)) <= max(0, C-1)
                counts['literal_inputs'] += 1
    result = dict(scope='new sparse paid IR theorem checks, no old audits',
                  counts=counts, records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(counts=counts, last=records[-4:])))


if __name__ == '__main__':
    main()
