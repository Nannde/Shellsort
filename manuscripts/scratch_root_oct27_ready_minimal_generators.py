"""Exact algebraic diagnostic: indispensable generators of ready layers.

No ordinary-input costs are inferred. Does not run an old verifier.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def jumps(k):
    if not k:
        return []
    old = jumps(k-1)
    return sorted([(t+p)/2 for p in (0, 1) for t in old]
                  + [F(1, 2), F(1, 2)+F(1, 2*3**k)])


def apery(H, k):
    multipliers = [2**a*3**(k-a) for a in range(k+1)]
    return [(H+1)*r-H*min((H+1)*(m*r//H)//m for m in multipliers)
            for r in range(H)]


def inspect(h, k):
    H = 1 << h
    w, old = apery(H, k), apery(H, k-1)
    original = [(H+1)*r for r in range(H)]
    locality_checks = formula_checks = 0
    for r in range(H):
        if w[r] < original[r]:
            assert 2*3**k*w[r] >= H*(H+1), (h, k, r)
        locality_checks += 1
    explicit = []
    for d in range(1, k+1):
        D = 2**d*3**(k-d+1)
        for j in range(1, 2**d, 2):
            explicit += [F(j, 2**d), F(j, 2**d)+F(1, D)]
            if H < 2*3**k:
                continue
            R = H*j//2**d
            z = F(H+1, D)-F(j, 2**d)
            gm = R+H*(-(-z.numerator//z.denominator))
            rp = R+-(-H//D)
            gp = R+(H+1)*(-(-H//D))
            assert w[R] == gm
            assert w[rp] == gp
            assert 2*3**k*gm >= H*(H+1)
            assert 2*3**k*gp >= H*(H+1)
            formula_checks += 2
    assert sorted(explicit) == jumps(k)
    assert min(b-a for a, b in zip(sorted(explicit), sorted(explicit)[1:])) == F(1, 2*3**k)
    residues = sorted({-(-H*t.numerator//t.denominator) for t in jumps(k)
                       if -(-H*t.numerator//t.denominator) < H})
    indispensable, redundant, inherited = [], [], []
    for r in residues:
        g = w[r]
        if g >= old[r]:
            inherited.append(r)
            continue
        witness = next((s for s in range(1, H) if s != r
                        and w[s]+w[(r-s) % H] == g), None)
        if witness is None:
            indispensable.append((r, g))
        else:
            redundant.append((r, witness))
    return dict(h=h, k=k, candidates=len(residues),
                indispensable_count=len(indispensable),
                redundant_count=len(redundant), inherited_count=len(inherited),
                locality_checks=locality_checks, formula_checks=formula_checks,
                indispensable=indispensable if h <= 6 else [],
                redundant=redundant if h <= 6 else [])


def main():
    records = [inspect(h, k) for h in range(3, 13)
               for k in range(1, min(h, 7)+1)]
    theorem_records = []
    for k in range(1, 4):
        h = (32*18**k-1).bit_length()
        record = inspect(h, k)
        assert record['indispensable_count'] == 2**(k+1)-2
        theorem_records.append(record)
    for k in range(1, 101):
        H = 32*18**k
        q = 2**k
        amin = F(q, 2*3**k)
        error_bound = F(3*6**k, H)
        assert error_bound + F(3*q, H) < amin/4
        assert 2*error_bound < F(1, 2)
    result = dict(scope='Exact semigroup generators only; no general word lower bound.',
                  records=records, theorem_records=theorem_records,
                  exact_rational_constant_checks=100)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2))
    print(json.dumps([{key: value for key, value in row.items()
                       if key not in ('indispensable', 'redundant')}
                      for row in records if row['h'] in (6, 10, 12)]))


if __name__ == '__main__':
    main()
