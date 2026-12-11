"""Vectorized finite diagnostic for low-order chain-allocation cost duals.

All stage states are genuine permutations. Uses retained-gap sortedness,
exact low-order residue-law conservation, and optionally all rank tails.
The floating optimum is diagnostic; saved primals get exact Fraction checks.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from pathlib import Path
from time import perf_counter
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack


def groups_for(n, word):
    x = np.array(list(permutations(range(n))), dtype=np.int16)
    groups = [x]
    for q in word:
        old = groups[-1]
        if q >= n:
            groups.append(old)
        else:
            groups.append(old[np.all(old[:, :-q] < old[:, q:], axis=1)])
    return groups


def insertion(x, q):
    a = list(x)
    w = 0
    for i in range(q, len(x)):
        key, j = a[i], i
        while j >= q and a[j-q] > key:
            a[j] = a[j-q]
            j -= q
            w += 1
        a[j] = key
    return tuple(a), w


def inversion_fees(group, q):
    fees = np.zeros(len(group), dtype=np.int32)
    for lag in range(q, group.shape[1], q):
        fees += np.sum(group[:, :-lag] > group[:, lag:], axis=1)
    return fees


def run(n, word, order=2, tails=True, save=False):
    start = perf_counter()
    groups = groups_for(n, word)
    positions = [np.argsort(g, axis=1) for g in groups]
    offsets = np.concatenate([[0], np.cumsum([len(g) for g in groups])])
    eq_rows, eq_cols, eq_values = [], [], []
    labels = []
    def row(cols, values, label):
        r = len(labels)
        eq_rows.extend([r]*len(cols))
        eq_cols.extend(cols)
        eq_values.extend(values)
        labels.append(label)
    for t, g in enumerate(groups):
        cols = np.arange(offsets[t], offsets[t+1])
        row(cols, np.ones(len(g), dtype=np.int8), dict(kind='normalization', t=t))
    for t, q in enumerate(word):
        for size in range(1, order+1):
            for selected in combinations(range(n), size):
                pre = positions[t][:, selected] % q
                post = positions[t+1][:, selected] % q
                powers = np.array([q**i for i in range(size)], dtype=np.int64)
                pre_codes = pre@powers
                post_codes = post@powers
                for code in np.unique(np.concatenate([pre_codes, post_codes])):
                    old = np.flatnonzero(pre_codes == code)+offsets[t]
                    new = np.flatnonzero(post_codes == code)+offsets[t+1]
                    cols = np.concatenate([old, new])
                    values = np.concatenate([np.ones(len(old), dtype=np.int8), -np.ones(len(new), dtype=np.int8)])
                    row(cols, values, dict(kind='residue', t=t, q=q, ranks=selected, code=int(code)))
    ae = coo_matrix((eq_values, (eq_rows, eq_cols)), shape=(len(labels), offsets[-1])).tocsr()
    be = np.array([1 if label['kind'] == 'normalization' else 0 for label in labels])
    del eq_rows, eq_cols, eq_values
    tail_rows, tail_cols, tail_values, tail_labels = [], [], [], []
    if tails:
        for t, q in enumerate(word):
            for lag in range(1, n):
                for u in range(1, n):
                    for v in range(u, n):
                        before = np.sum((groups[t][:, :-lag] >= v)&(groups[t][:, lag:] < u), axis=1)
                        after = np.sum((groups[t+1][:, :-lag] >= v)&(groups[t+1][:, lag:] < u), axis=1)
                        old = np.flatnonzero(before)
                        new = np.flatnonzero(after)
                        if not len(old) and not len(new):
                            continue
                        r = len(tail_labels)
                        cols = np.concatenate([old+offsets[t], new+offsets[t+1]])
                        vals = np.concatenate([-before[old], after[new]])
                        tail_rows.extend([r]*len(cols))
                        tail_cols.extend(cols)
                        tail_values.extend(vals)
                        tail_labels.append(dict(kind='tail', t=t, lag=lag, u=u, v=v))
    au = coo_matrix((tail_values, (tail_rows, tail_cols)), shape=(len(tail_labels), offsets[-1])).tocsr()
    c = -np.concatenate([inversion_fees(g, word[t]) if t < len(word) else np.zeros(len(g), dtype=np.int32)
                         for t, g in enumerate(groups)])
    answer = linprog(c, A_eq=ae, b_eq=be,
                     A_ub=au if tails else None, b_ub=np.zeros(len(tail_labels)) if tails else None,
                     bounds=(0, None), method='highs')
    assert answer.success, answer.message
    true = 0
    witness = None
    for original in groups[0]:
        x, total = tuple(map(int, original)), 0
        for q in word:
            x, w = insertion(x, q)
            total += w
        if total > true:
            true, witness = total, list(map(int, original))
    weights = [F(float(z)).limit_denominator(1000000) for z in answer.x]
    def exact_rows(matrix, rhs, equality):
        for i in range(matrix.shape[0]):
            total = sum((weights[int(col)]*int(value) for col, value in
                         zip(matrix.indices[matrix.indptr[i]:matrix.indptr[i+1]],
                             matrix.data[matrix.indptr[i]:matrix.indptr[i+1]])), F(0))
            if equality:
                if total != int(rhs[i]):
                    return False
            elif total > 0:
                return False
        return True
    feasible = all(z >= 0 for z in weights) and exact_rows(ae, be, True) and exact_rows(au, None, False)
    exact_cost = sum((-int(fee)*weight for fee, weight in zip(c, weights)), F(0))
    out = dict(n=n, word=word, order=order, tails=tails, trueWorst=true,
               relaxedDiagnostic=float(-answer.fun), exactFeasible=feasible,
               rationalCost=str(exact_cost), groupSizes=list(map(len, groups)),
               equalityCount=len(labels), tailCount=len(tail_labels),
               trueWitness=witness, elapsedSeconds=round(perf_counter()-start, 3))
    if feasible and save:
        out['laws'] = [[dict(permutation=list(map(int, x)), weight=str(weights[offsets[t]+i]))
                        for i, x in enumerate(g) if weights[offsets[t]+i]]
                       for t, g in enumerate(groups)]
    return out


def main():
    rows = []
    cases = [(7, [6, 5, 4, 3, 2, 1]), (7, [4, 5, 3, 2, 1]),
             (7, [5, 2, 3, 1]), (8, [5, 3, 2, 1]), (8, [7, 5, 3, 2, 1])]
    for n, word in cases:
        out = run(n, word, 2, True, True)
        rows.append(out)
        print(json.dumps({k: v for k, v in out.items() if k != 'laws'}), flush=True)
        Path('scratch-root-fast-genuine-law-relaxation-search.json').write_text(
            json.dumps(rows, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
