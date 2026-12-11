"""Discover a uniform-length actual two-pass certificate after anchors3,4.

Unregistered experiment. No frozen source is modified or imported.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def extensions(n):
    pred = [sum(1 << (i-q) for q in [3, 4] if i >= q) for i in range(n)]
    x = [0]*n
    def visit(mask, rank):
        if rank == n:
            yield tuple(x)
            return
        for i in range(n):
            if not (mask >> i & 1) and pred[i] & mask == pred[i]:
                x[i] = rank
                yield from visit(mask | (1 << i), rank+1)
    yield from visit(0, 0)


def normalize(x):
    values = {a: i for i, a in enumerate(sorted(x))}
    return tuple(values[a] for a in x)


def output_at(x, i):
    # At most one of these adjacent gap2 edges can be inverted.
    if i >= 2 and x[i-2] > x[i]:
        return x[i-2]
    if i+2 < len(x) and x[i] > x[i+2]:
        return x[i+2]
    return x[i]


def edge_fee(x):
    # Appending indexj completes W2 edge(j-2,j) and W1 edge(j-3,j-2).
    j = len(x)-1
    return int(x[j-2] > x[j]) + int(output_at(x, j-3) > output_at(x, j-2))


def initial_fee(x):
    n = len(x)
    return sum(x[i] > x[i+2] for i in range(n-2)) + sum(
        output_at(x, i) > output_at(x, i+1) for i in range(n-3))


def terminal_fee(x):
    n = len(x)
    return sum(output_at(x, i) > output_at(x, i+1) for i in [n-3, n-2])


def main():
    states = list(extensions(10))
    index = {x: i for i, x in enumerate(states)}
    edges = []
    for x in extensions(11):
        edges.append((index[normalize(x[:10])], index[normalize(x[1:])], edge_fee(x)))
    a = lil_matrix((len(states)+1, len(edges)))
    for j, (u, v, fee) in enumerate(edges):
        a[u, j] += 1
        a[v, j] -= 1
        a[-1, j] = 1
    be = np.zeros(len(states)+1)
    be[-1] = 1
    c = -np.array([fee for _, _, fee in edges])
    result = linprog(c, A_eq=a.tocsr(), b_eq=be, bounds=(0, None), method='highs')
    assert result.success
    lam = F(float(-result.fun)).limit_denominator(1000000)
    # Dual of -fee circulation: lam+h(u)-h(v)>=fee.
    h = [F(float(-z)).limit_denominator(1000000) for z in result.eqlin.marginals[:-1]]
    assert all(lam+h[u]-h[v] >= fee for u, v, fee in edges)
    flow = [F(float(z)).limit_denominator(1000000) for z in result.x]
    assert sum(flow) == 1 and all(z >= 0 for z in flow)
    mass = [F(0)]*len(states)
    for price, (u, v, fee) in zip(flow, edges):
        mass[u] += price
        mass[v] -= price
    assert all(z == 0 for z in mass)
    assert sum(price*fee for price, (_, _, fee) in zip(flow, edges)) == lam
    max_start = max(F(initial_fee(x))+h[i] for i, x in enumerate(states))
    max_end = max(F(terminal_fee(x))-h[i] for i, x in enumerate(states))
    constant = max_start+max_end-10*lam
    data = dict(anchors=[3, 4], suffix=[2, 1], stateLength=10,
                states=[dict(permutation=x, potential=str(h[i])) for i, x in enumerate(states)],
                meanFee=str(lam), edges=len(edges),
                optimalFlow=[dict(index=i, u=edges[i][0], v=edges[i][1],
                                  fee=edges[i][2], weight=str(z)) for i, z in enumerate(flow) if z],
                maxInitialMinusPotential=str(max_start), maxTerminalPlusPotential=str(max_end),
                additiveConstant=str(constant),
                scope='UniformN conditional suffix only; anchors may cost a lot.')
    Path('scratch-root-anchor34-local-automaton-certificate.json').write_text(
        json.dumps(data, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in data.items() if k != 'states'}))


if __name__ == '__main__':
    main()
