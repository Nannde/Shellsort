"""Exact finite audit of the collective kinetic-merge parking proof."""
from itertools import product
from random import Random
from fractions import Fraction
from collections import Counter
from pathlib import Path
import json


def invminus(p, signs):
    z = [a for a in p if not signs[a]]
    return sum(a > b for i, a in enumerate(z) for b in z[i+1:])


def apply(signs, selected):
    N = len(signs)
    p = list(range(N))
    T = M = V = 0
    rows = 0
    for i in sorted({a for a, b in selected}, reverse=True):
        partners = sorted(b for a, b in selected if a == i)
        assert p[i] == i
        positions = [p.index(b) for b in partners]
        assert all(site > i for site in positions)
        pd = positions[-1]
        m = sum(not signs[p[site]] for site in range(i+1, pd+1))
        vb = invminus(p, signs)
        for b in partners:
            x, y = p.index(i), p.index(b)
            p[x], p[y] = p[y], p[x]
        va = invminus(p, signs)
        assert va-vb <= m-len(partners) <= pd-i-len(partners)
        T += pd-i
        M += len(partners)
        V = va
        assert T >= M+V
        rows += 1
    position = {a: i for i, a in enumerate(p)}
    assert all((position[a]-a)*(1 if signs[a] else -1) >= 0 for a in range(N))
    foot = sum(abs(position[a]-a) for a in range(N))
    assert foot == 2*T >= 2*len(selected)
    return tuple(p), rows


def main():
    total = Counter()
    for N in range(1, 9):
        for signs in product(range(2), repeat=N):
            edges = [(a, b) for a in range(N) for b in range(a+1, N) if signs[a] and not signs[b]]
            for mask in range(1 << len(edges)):
                selected = [e for t, e in enumerate(edges) if (mask >> t) & 1]
                p, rows = apply(signs, selected)
                total.update(exhaustive_cases=1, whole_rows=rows, selected_transpositions=len(selected))
    rng = Random(27102026)
    for _ in range(5000):
        N = rng.randrange(2, 33)
        values = sorted(rng.sample(range(10000), N))
        signs = [rng.randrange(2) for _ in range(N)]
        cutoff = rng.randrange(1, 10000)
        selected = [(a, b) for a in range(N) for b in range(a+1, N)
                    if signs[a] and not signs[b] and values[b]-values[a] < cutoff and rng.randrange(2)]
        expected, rows = apply(signs, selected)
        p = list(range(N))
        for a, b in sorted(selected, key=lambda e: (Fraction(values[e[1]]-values[e[0]], 2), e)):
            x, y = p.index(a), p.index(b)
            p[x], p[y] = p[y], p[x]
        assert tuple(p) == expected
        total.update(nonuniform_kinetic_cases=1, whole_rows=rows, selected_transpositions=len(selected))
    out = dict(scope='All-size proof in companion note; finite exhaustive and nonuniform kinetic calibration.', totals=dict(total))
    Path('scratch-agent-oct27b-lower-kinetic-merge-parking-audit.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
    print(json.dumps(out))


if __name__ == '__main__':
    main()
