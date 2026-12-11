"""Complete insertion, exact N9 maxima, and paid all-length block lifts."""
from itertools import permutations
from pathlib import Path
import json
import numpy as np

W = (5, 6, 3, 4, 2, 1)
D = tuple(sorted(W, reverse=True))
X = (2, 4, 6, 0, 7, 8, 1, 3, 5)


def execute(x, word):
    a = list(x)
    moves = comparisons = scans = roots = 0
    per_pass = []
    for g in word:
        start_w = moves
        for i in range(g, len(a)):
            scans += 1
            v, j, local = a[i], i, 0
            while j >= g:
                comparisons += 1
                if a[j-g] <= v:
                    break
                a[j] = a[j-g]
                j -= g
                moves += 1
                local += 1
            a[j] = v
            roots += bool(local and j < g)
        per_pass.append(moves-start_w)
    assert comparisons == scans+moves-roots
    return a, moves, comparisons, scans, roots, per_pass


def prefix(n):
    seen, word = set(), []
    def acquire(g):
        if g >= n or g in seen:
            return
        acquire(2*g)
        acquire(3*g)
        seen.add(g)
        word.append(g)
    for g in (9, 10, 12, 15, 18):
        acquire(g)
    assert all(g >= 9 for g in word)
    return word


def check_parents(n, word):
    held = {0}
    for g in word:
        assert all(k*g >= n or k*g in held for k in (2, 3))
        # Independent positive-combination closure, including inert requests.
        for i in range(g, n):
            if i-g in held:
                held.add(i)


def vector_moves(originals, word):
    # Masked literal complete insertion, not the discovery inversion scorer.
    a = originals.copy()
    costs = np.zeros(len(a), dtype=np.int64)
    rows = np.arange(len(a))
    for g in word:
        for i in range(g, a.shape[1]):
            keys = a[:, i].copy()
            positions = np.full(len(a), i, dtype=np.int16)
            active = positions >= g
            while np.any(active):
                selected = rows[active]
                js = positions[active]
                success = a[selected, js-g] > keys[selected]
                selected, js = selected[success], js[success]
                active[:] = False
                if len(selected):
                    a[selected, js] = a[selected, js-g]
                    positions[selected] -= g
                    costs[selected] += 1
                    active[selected] = positions[selected] >= g
            a[rows, positions] = keys
    assert np.all(a == np.arange(a.shape[1]))
    return costs


def audit():
    original_cost = execute(X, W)
    descending_cost = execute(X, D)
    assert original_cost[1:5] == (7, 37, 33, 3)
    assert descending_cost[1:5] == (15, 40, 33, 8)
    originals = np.array(list(permutations(range(9))), dtype=np.int16)
    before, after = vector_moves(originals, W), vector_moves(originals, D)
    assert (int(before.max()), int(after.max())) == (16, 19)
    maxima = []
    for word, costs in ((W, before), (D, after)):
        ix = int(costs.argmax())
        witness = list(map(int, originals[ix]))
        assert execute(witness, word)[1] == int(costs[ix])
        maxima.append(dict(word=word, maximum_moves=int(costs[ix]), witness=witness))
    lifts = []
    for k in list(range(1, 33)) + [100, 1000]:
        for r in range(9):
            n = 9*k+r
            initial = [9*b+v for b in range(k) for v in X] + list(range(9*k,n))
            high = prefix(n)
            word = high+list(W)
            check_parents(n, word)
            reordered = sorted(word, reverse=True)
            left, right = execute(initial, word), execute(initial, reordered)
            assert left[0] == right[0] == list(range(n))
            assert not any(left[-1][:len(high)])
            assert not any(right[-1][:len(high)])
            b = sum(n-g for g in word)
            assert left[1:5] == (7*k, b+7*k-3, b, 3)
            assert right[1:5] == (15*k, b+15*k-8, b, 8)
            assert right[1]-left[1] == 8*k
            assert right[2]-left[2] == 8*k-5
            lifts.append(dict(n=n, blocks=k, tail=r, passes=len(word), scans=b,
                              original_moves=left[1], descending_moves=right[1],
                              comparison_increase=right[2]-left[2]))
    report = dict(status='PASS', exhaustive_n9_inputs=len(originals), maxima=maxima,
                  lift_cases=len(lifts), lifts=lifts,
                  scope='Exact finite cost tests plus analytic all-N construction in companion note.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k != 'lifts'}))


if __name__ == '__main__':
    audit()
