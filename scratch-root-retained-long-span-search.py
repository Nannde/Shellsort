"""Exploration only: exact binary retained p/h long-inversion drop ratios.

No imports or mutations of registered proof/verifier/audit files.
"""
from pathlib import Path
from fractions import Fraction
import json
import random


def gap_inv(b, g):
    answer = 0
    for r in range(min(g, len(b))):
        ones = 0
        for i in range(r, len(b), g):
            if b[i]:
                ones += 1
            else:
                answer += ones
    return answer


def gap_sort(b, q):
    y = b[:]
    for a in range(min(q, len(b))):
        chain = list(range(a, len(b), q))
        z = sum(b[i] == 0 for i in chain)
        for j, i in enumerate(chain):
            y[i] = int(j >= z)
    return y


def measure(b, d, p, h, q):
    n = len(b)
    assert all(b[i] <= b[i+g] for g in (p, h) for i in range(n-g))
    w = gap_inv(b, q)
    short = sum(b[i] > b[i+k*q] for k in (1, 2) for i in range(max(0, n-k*q)))
    long = w-short
    if not long:
        return None
    y = gap_sort(b, q)
    drop = gap_inv(b, d)-gap_inv(y, d)
    assert drop >= 0
    return Fraction(drop, long), drop, long, w


def make_filter(n, p, h, rng, density):
    # A zero downset, built by closing independent seeds under predecessors.
    b = [1]*n
    stack = [i for i in range(n) if rng.random() < density]
    while stack:
        i = stack.pop()
        if not b[i]:
            continue
        b[i] = 0
        for g in (p, h):
            if i >= g:
                stack.append(i-g)
    return b


def main():
    rng = random.Random(20261011332)
    rows = []
    checks = 0
    for d, q, length in [(4, 5, 12), (4, 9, 16), (4, 17, 20),
                          (8, 33, 18), (16, 65, 16), (32, 129, 14)]:
        p, h, n = q+d, q+2, q*length
        assert 3*q-h >= 2*(p-q)
        best = None
        best_b = None
        paid = 0
        for _ in range(400):
            density = rng.choice([0.0005, 0.002, 0.008, 0.03, 0.12, 0.4])
            b = make_filter(n, p, h, rng, density)
            z = measure(b, d, p, h, q)
            checks += 1
            if z:
                paid += 1
                if best is None or z[0] < best[0]:
                    best, best_b = z, b
        if best is not None:
            # Local legal single-bit flips: this maintains the original poset.
            for _ in range(2):
                indices = list(range(n))
                rng.shuffle(indices)
                for i in indices:
                    value = 1-best_b[i]
                    if value == 0 and any(i >= g and best_b[i-g] for g in (p, h)):
                        continue
                    if value == 1 and any(i+g < n and not best_b[i+g] for g in (p, h)):
                        continue
                    best_b[i] = value
                    z = measure(best_b, d, p, h, q)
                    checks += 1
                    if z is None or z[0] > best[0]:
                        best_b[i] = 1-value
                    else:
                        best = z
        rows.append(dict(d=d, q=q, p=p, h=h, n=n, longFilters=paid,
                         ratio=None if best is None else str(best[0]),
                         drop=None if best is None else best[1],
                         long=None if best is None else best[2],
                         allMoves=None if best is None else best[3],
                         bits=best_b))
    audit = dict(exactChecks=checks, rows=rows,
                 scope='Exploratory ratios, no general theorem or verification claim.')
    Path('scratch-root-retained-long-span-search.json').write_text(
        json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(exactChecks=checks,
                         rows=[{k: v for k, v in row.items() if k != 'bits'} for row in rows]),
                     indent=2))


if __name__ == '__main__':
    main()
