"""Independent exact regression checks for PF7--10 repairs.

No previous verifier imports; no floating-point entropy comparisons.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from pathlib import Path
import json


def execute(x, word):
    a = list(x)
    bits = []
    moves = 0
    for g in word:
        for i in range(g, len(a)):
            j = i
            while j >= g:
                success = a[j-g] > a[j]
                bits.append(int(success))
                if not success:
                    break
                a[j-g], a[j] = a[j], a[j-g]
                moves += 1
                j -= g
    return tuple(a), tuple(bits), moves


def invert(y, word, bits):
    # Recover all exchange locations from control flow and comparison bits.
    actions = []
    cursor = 0
    for g in word:
        for i in range(g, len(y)):
            j = i
            while j >= g:
                bit = bits[cursor]
                cursor += 1
                if not bit:
                    break
                actions.append((j-g, j))
                j -= g
    assert cursor == len(bits)
    a = list(y)
    for i, j in reversed(actions):
        a[i], a[j] = a[j], a[i]
    return tuple(a)


def inversions(x):
    return sum(x[i] > x[j] for i in range(len(x))
               for j in range(i+1, len(x)))


def audit():
    counts = defaultdict(int)
    for n in range(2, 7):
        originals = list(permutations(range(n)))
        for length in range(5):
            for word in product(range(2, n), repeat=length):
                fibers = defaultdict(set)
                traces = set()
                scan = sum(n-g for g in word)
                for x in originals:
                    y, bits, moves = execute(x, word)
                    assert invert(y, word, bits) == x
                    assert bits not in fibers[y]
                    fibers[y].add(bits)
                    traces.add(bits)
                    assert max(scan, moves) <= len(bits) <= scan+moves
                    counts['recovered_prefix_histories'] += 1
                ordered = sorted(traces)
                for left, right in zip(ordered, ordered[1:]):
                    assert right[:len(left)] != left
                for codes in fibers.values():
                    kraft = sum((Fraction(1, 2**len(t)) for t in codes), Fraction())
                    assert kraft <= 1
                    counts['exact_conditional_kraft_checks'] += 1
                counts['prefix_words'] += 1

    partitions = {}
    for n in range(1, 9):
        z = sum((Fraction(1, 2**inversions(x))
                 for x in permutations(range(n))), Fraction())
        z_product = Fraction(1)
        for i in range(1, n+1):
            z_product *= sum((Fraction(1, 2**r) for r in range(i)), Fraction())
        assert z == z_product and z <= 2**n
        partitions[n] = str(z)
        counts['exact_partition_checks'] += 1
    # For the rational Gibbs law on S4, H_2 - E Inv = log_2 Z4 > 2.
    assert Fraction(partitions[4]) == Fraction(315, 64) > 4

    # P=(2,3) leaves only disjoint adjacent inversions for EVERY input.
    for n in range(2, 9):
        for x in permutations(range(n)):
            y, _, _ = execute(x, tuple(g for g in (2, 3) if g < n))
            assert all(y[i] < y[j] for i in range(n) for j in range(i+2, n))
            z, _, w = execute(y, (1,))
            assert z == tuple(range(n)) and w == inversions(y) <= n//2
            counts['literal_two_three_tail_histories'] += 1
    # N32: even replacing the erroneous c0 by the valid bit-unit constant 1
    # cannot repair deletion of E W_P from the left side.
    n = 32
    scan = (n-2)+(n-3)
    tail_cap = n//2
    assert factorial(n) > 2**(scan+n+tail_cap)
    result = dict(status='PASS', counts=dict(counts), partitions=partitions,
                  suffix_counter=dict(n=n, prefix=[2, 3], suffix=[1],
                                      prefix_scans=scan, universal_tail_moves_cap=tail_cap,
                                      exact_test='32! > 2^(59+32+16)'),
                  scope='Exact finite regressions; all-N arguments are in the proof note.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    audit()
