"""Read-only reuse of the registered exact rank-count map for diagnostics.

Does not run the frozen verifier main or overwrite any registered artifact.
New certificates are exact checked but remain exploratory until separately
proved/audited. Normalized rank graphs require coprime retained anchors.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import importlib.util
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


ROOT = Path(__file__).resolve().parent
source = ROOT/'verify_root_residue_congestion_potential.py'
spec = importlib.util.spec_from_file_location('registered_readonly_countmap', source)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def probe(k, p, word):
    states, edges = old.graph(k, p, word)
    a = lil_matrix((len(states)+1, len(edges)))
    for j, (u, v, color, w) in enumerate(edges):
        a[u, j] += 1
        a[v, j] -= 1
        a[-1, j] = 1
    rhs = np.zeros(len(states)+1)
    rhs[-1] = 1
    c = -np.array([w for _, _, _, w in edges])
    result = linprog(c, A_eq=a.tocsr(), b_eq=rhs, bounds=(0, None), method='highs')
    assert result.success
    rate = F(float(-result.fun)).limit_denominator(1000000)
    h = [F(float(z)).limit_denominator(1000000) for z in result.eqlin.marginals[:-1]]
    # lam+h(v)-h(u)>=fee, matching old rank-graph convention.
    assert all(rate+h[v]-h[u] >= w for u, v, color, w in edges)
    flow = [F(float(z)).limit_denominator(1000000) for z in result.x]
    assert sum(flow) == 1 and all(z >= 0 for z in flow)
    balance = [F(0)]*len(states)
    for z, (u, v, color, w) in zip(flow, edges):
        balance[u] += z
        balance[v] -= z
    assert all(z == 0 for z in balance)
    assert sum(z*w for z, (_, _, _, w) in zip(flow, edges)) == rate
    corrections = []
    for rem in range(k):
        terminal = old.normalize(tuple(int(r < rem) for r in range(k)))
        corrections.append(str(h[states.index(terminal)]-h[0]))
    return dict(k=k, p=p, word=word, states=len(states), edges=len(edges),
                exactGraphRate=str(rate), terminalCorrections=corrections,
                potentials=[dict(state=s, h=str(h[i])) for i, s in enumerate(states)],
                optimalFlow=[dict(source=states[u], target=states[v], color=color,
                                  fee=w, weight=str(z)) for z, (u, v, color, w) in zip(flow, edges) if z])


def main():
    results = []
    cases = [(4, 5, [3, 2, 1]), (4, 5, [3, 1]), (4, 5, [2, 1]),
             (5, 6, [4, 3, 2, 1]), (5, 6, [4, 2, 1]),
             (6, 7, [5, 4, 3, 2, 1]), (6, 7, [4, 3, 2, 1]),
             (7, 8, [6, 4, 3, 2, 1])]
    for k, p, word in cases:
        row = probe(k, p, word)
        results.append(row)
        print(json.dumps({key: value for key, value in row.items()
                          if key not in ['potentials', 'optimalFlow']}), flush=True)
        (ROOT/'scratch-root-nonmatching-rank-graph-probe.json').write_text(
            json.dumps(dict(sourceSHA256=hashlib.sha256(source.read_bytes()).hexdigest(),
                            rows=results), indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
