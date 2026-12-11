"""Discover an exact rational dual for the six-key genuine-law relaxation.

This is an unregistered experiment. An independent verifier must check the
saved certificate; floating optimization status is not an exact claim.
"""
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, hstack


def inversion_fee(x, q):
    return sum(x[i] > x[j] for i in range(len(x))
               for j in range(i+q, len(x), q))


def tail(x, lag, u, v):
    return sum(x[i] >= v and x[i+lag] < u for i in range(len(x)-lag))


def build(n, word, order):
    states = list(permutations(range(n)))
    groups = [[x for x in states
               if all(x[i] < x[i+q] for q in word[:t] for i in range(n-q))]
              for t in range(len(word)+1)]
    offsets = [0]
    for group in groups:
        offsets.append(offsets[-1]+len(group))
    eq, ub, labels_e, labels_u = [], [], [], []
    for t, group in enumerate(groups):
        eq.append({offsets[t]+i: 1 for i in range(len(group))})
        labels_e.append(dict(kind='normalization', t=t))
    for t, q in enumerate(word):
        positions = {x: tuple(x.index(a) for a in range(n)) for x in groups[t]+groups[t+1]}
        for size in range(1, order+1):
            for ranks in combinations(range(n), size):
                patterns = sorted({tuple(positions[x][a] % q for a in ranks) for x in positions})
                for pattern in patterns:
                    row = {}
                    for stage, sign in [(t, 1), (t+1, -1)]:
                        for i, x in enumerate(groups[stage]):
                            if tuple(positions[x][a] % q for a in ranks) == pattern:
                                row[offsets[stage]+i] = sign
                    eq.append(row)
                    labels_e.append(dict(kind='residue', t=t, q=q, ranks=ranks, pattern=pattern))
        for lag in range(1, n):
            for u in range(1, n):
                for v in range(u, n):
                    row = {}
                    for stage, sign in [(t, -1), (t+1, 1)]:
                        for i, x in enumerate(groups[stage]):
                            z = tail(x, lag, u, v)
                            if z:
                                row[offsets[stage]+i] = sign*z
                    if row:
                        ub.append(row)
                        labels_u.append(dict(kind='tail', t=t, lag=lag, u=u, v=v))
    def matrix(rows):
        a = lil_matrix((len(rows), offsets[-1]))
        for j, row in enumerate(rows):
            for i, z in row.items():
                a[j, i] = z
        return a.tocsr()
    ae, au = matrix(eq), matrix(ub)
    be = np.array([1 if label['kind'] == 'normalization' else 0 for label in labels_e])
    c = np.array([-inversion_fee(x, word[t]) if t < len(word) else 0
                  for t, group in enumerate(groups) for x in group])
    return groups, offsets, eq, ub, labels_e, labels_u, ae, au, be, c


def main():
    n, word, order = 6, [5, 3, 2, 1], 2
    groups, offsets, eq, ub, le, lu, ae, au, be, c = build(n, word, order)
    result = linprog(c, A_eq=ae, b_eq=be, A_ub=au, b_ub=np.zeros(len(ub)),
                     bounds=(0, None), method='highs')
    assert result.success
    # Select a less opaque optimal dual by minimizing the sum of absolute
    # multipliers, with exact objective bound8 imposed before reconstruction.
    cover = hstack([-ae.T, ae.T, -au.T]).tocsr()
    budget = np.concatenate([be, -be, np.zeros(len(ub))])[None, :]
    prices = np.ones(2*len(eq)+len(ub))
    simple = linprog(prices, A_ub=cover, b_ub=c, A_eq=budget, b_eq=[8],
                     bounds=(0, None), method='highs')
    assert simple.success
    y = [Fraction(float(simple.x[i]-simple.x[len(eq)+i])).limit_denominator(1000000)
         for i in range(len(eq))]
    z = [Fraction(float(x)).limit_denominator(1000000) for x in simple.x[2*len(eq):]]
    assert all(x >= 0 for x in z)
    lhs = [Fraction(0)]*len(c)
    for multipliers, rows in [(y, eq), (z, ub)]:
        for price, row in zip(multipliers, rows):
            for i, a in row.items():
                lhs[i] += price*a
    slacks = [lhs[i]+int(c[i]) for i in range(len(c))]
    assert all(x >= 0 for x in slacks)
    bound = sum(y[i]*int(be[i]) for i in range(len(be)))
    assert bound == 8
    certificate = dict(n=n, word=word, order=order, exactBound=str(bound),
                       equality=[dict(**label, price=str(price)) for label, price in zip(le, y) if price],
                       inequality=[dict(**label, price=str(price)) for label, price in zip(lu, z) if price],
                       scope='An exact dual bound for this finite relaxation, not general temporal closure.')
    Path('scratch-root-coherent-checkpoint-pair-dual-certificate.json').write_text(
        json.dumps(certificate, indent=2), encoding='utf-8')
    print(json.dumps(dict(bound=str(bound), stateColumns=len(c),
                          groupSizes=list(map(len, groups)), equalityTerms=len(certificate['equality']),
                          inequalityTerms=len(certificate['inequality']),
                          normalization=[item for item in certificate['equality'] if item['kind']=='normalization'],
                          maxDenominator=max(price.denominator for price in y+z),
                          zeroSlackColumns=sum(s == 0 for s in slacks))))


if __name__ == '__main__':
    main()
