"""Exact counterexample to descending reordering of matching sweep networks."""
from pathlib import Path
import json


def closure(n, generators):
    held = {0}
    for i in range(1, n):
        if any(i >= g and i-g in held for g in generators):
            held.add(i)
    return held


def insertion(a, g):
    a = list(a)
    w = c = 0
    for i in range(g, len(a)):
        v, j = a[i], i
        while j >= g:
            c += 1
            if a[j-g] <= v:
                break
            a[j] = a[j-g]
            j -= g
            w += 1
        a[j] = v
    return a, w, c


def sweep(a, g):
    a = list(a)
    w = 0
    for i in range(g, len(a)):
        if a[i-g] > a[i]:
            a[i-g], a[i] = a[i], a[i-g]
            w += 1
    return a, w


def audit():
    n = 24
    word = [12, 14, 16, 8, 4, 6, 2, 9, 3, 1]
    desc = sorted(word, reverse=True)
    binary = [0,0,1,0,0,0,0,0,0,0,1,1,1,0,1,0,1,0,1,1,0,1,1,1]
    indices = sorted(range(n), key=lambda i: (binary[i], i))
    distinct = [0]*n
    for rank, i in enumerate(indices):
        distinct[i] = rank
    premises = []
    generators = []
    for g in word:
        held = closure(n, generators)
        assert all(k*g >= n or k*g in held for k in (2, 3))
        premises.append(dict(gap=g, held_below_n=sorted(held)))
        generators.append(g)
    cases = []
    for original in (binary, distinct):
        a, b = original[:], original[:]
        moves = comparisons = 0
        for g in word:
            a, w, c = insertion(a, g)
            b, sw = sweep(b, g)
            assert a == b and w == sw
            moves += w
            comparisons += c
        assert a == sorted(original)
        a, b = original[:], original[:]
        checkpoints = []
        for g in desc:
            a, _, _ = insertion(a, g)
            b, _ = sweep(b, g)
            checkpoints.append(dict(gap=g, insertion=a[:], sweep=b[:]))
        assert a == sorted(original)
        assert b != sorted(original)
        bad = [i for i in range(n-1) if b[i] > b[i+1]]
        cases.append(dict(original=original, original_word_moves=moves,
                          original_word_comparisons=comparisons,
                          descending_network_output=b, inverted_neighbors=bad,
                          descending_checkpoints=checkpoints))
    result = dict(status='PASS', n=n, word=word, descending=desc,
                  scans=sum(n-g for g in word), parent_certificates=premises,
                  cases=cases,
                  scope='One explicit finite counterexample; original matching property has a closure proof.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k not in ('cases', 'parent_certificates')}))
    for case in cases:
        print(json.dumps({k: v for k, v in case.items() if k != 'descending_checkpoints'}))


if __name__ == '__main__':
    audit()
