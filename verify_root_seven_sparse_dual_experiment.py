"""Mutable exact follow-up to §336. Independent of discovery LP code."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import json


def insertion(x, q):
    a = list(x)
    moves = 0
    for i in range(q, len(a)):
        key, j = a[i], i
        while j >= q and a[j-q] > key:
            a[j] = a[j-q]
            j -= q
            moves += 1
        a[j] = key
    return tuple(a), moves


def fee(x, q):
    return sum(a > b for r in range(q) for i, a in enumerate(x[r::q])
               for b in x[r::q][i+1:])


def main():
    root = Path(__file__).resolve().parent
    cert = json.loads((root/'scratch-root-coherent-checkpoint-seven-sparse-dual-experiment.json').read_text())
    n, word = cert['n'], cert['word']
    assert n == 7 and word == [5, 3, 2, 1] and not cert['inequality']
    states = list(permutations(range(n)))
    counts, zero_slacks = [], []
    for t in range(len(word)+1):
        group = [x for x in states if all(x[i] < x[i+q]
                 for q in word[:t] for i in range(n-q))]
        zeros = 0
        for x in group:
            price = F(0)
            for item in cert['equality']:
                if item['kind'] == 'normalization':
                    if item['t'] == t:
                        price += F(item['price'])
                elif item['kind'] == 'residue':
                    event = tuple(x.index(a) % item['q'] for a in item['ranks']) == tuple(item['pattern'])
                    if item['t'] == t:
                        price += F(item['price'])*event
                    if item['t']+1 == t:
                        price -= F(item['price'])*event
                else:
                    raise AssertionError('unknown row')
            cost = fee(x, word[t]) if t < len(word) else 0
            assert price >= cost
            zeros += price == cost
        counts.append(len(group))
        zero_slacks.append(zeros)
    bound = sum((F(i['price']) for i in cert['equality']
                 if i['kind'] == 'normalization'), F(0))
    assert bound == F(cert['exactBound']) == 12
    histogram = Counter()
    worst = None
    literal_checks = 0
    for original in states:
        x, cost = original, 0
        for q in word:
            y, moves = insertion(x, q)
            assert moves == fee(x, q)
            literal_checks += 1
            for item in cert['equality']:
                if item['kind'] != 'residue' or item['q'] != q:
                    continue
                before = tuple(x.index(a) % q for a in item['ranks'])
                after = tuple(y.index(a) % q for a in item['ranks'])
                assert before == after
            cost += moves
            x = y
        assert x == tuple(range(n))
        histogram[cost] += 1
        if cost == bound and worst is None:
            worst = original
    assert max(histogram) == 12 and worst is not None
    output = dict(n=n, word=word, exactBound=str(bound), actualWorst=12,
                  groupSizes=counts, stateColumns=sum(counts), zeroSlackColumns=zero_slacks,
                  dualTerms=len(cert['equality']), tailPrices=0,
                  originalInputs=len(states), literalIndependentChecks=literal_checks,
                  worstInput=list(worst), histogram={str(k): histogram[k] for k in sorted(histogram)},
                  scope='Finite second sparse certificate only; no scaling theorem.')
    (root/'scratch-root-seven-sparse-dual-experiment-audit.json').write_text(
        json.dumps(output, indent=2), encoding='utf-8')
    print(json.dumps(output))


if __name__ == '__main__':
    main()
