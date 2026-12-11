"""Independent finite checks for the ordered q-chain boundary hull lemma.

Standard library only. Reads no project source and writes only the new audit.
Finite checks supplement the proof; they do not establish infinite quantifiers.
"""
from itertools import permutations
from math import gcd
from pathlib import Path
import hashlib
import json
import random


def ceil_div(n, d):
    return (n + d - 1) // d


def chains(n, q):
    return [list(range(r, n, q)) for r in range(min(n, q))]


def boundary(c, g, h):
    return c < h or c >= g - h


def source(n, g, lam):
    order = sorted(range(n), key=lambda i: ((lam * i) % g, i))
    x = [0] * n
    for rank, i in enumerate(order):
        x[i] = rank
    return x


def qsort(x, q):
    z = list(x)
    for ch in chains(len(x), q):
        for i, value in zip(ch, sorted(x[j] for j in ch)):
            z[i] = value
    return z


def inversion_count(x, d):
    return sum(x[i] > x[j] for i in range(len(x))
               for j in range(i + d, len(x), d))


def support(x, y):
    return {i for i in range(len(x)) if x[i] != y[i]}


def cap(n, g, h):
    return min(n, min(g, 2 * h) * ceil_div(n, g))


COUNTS = dict(geometry_cases=0, geometry_chains=0, fiber_checks=0,
              source_cases=0, source_pair_bounds=0, exhaustive_edit_cases=0,
              random_edit_cases=0, edit_pair_bounds=0, full_circle_cases=0,
              empty_boundary_cases=0, truncated_chain_cases=0)


def check_geometry(n, g, lam, q, b, h, r):
    assert gcd(lam, g) == 1 and (lam * q + b) % g == 0
    chs = chains(n, q)
    assert max(map(len, chs)) == ceil_div(n, q) <= r
    colors = [(lam * i) % g for i in range(n)]
    B = b * (r - 1)
    EH = {i for i, c in enumerate(colors) if boundary(c, g, h)}
    EH_B = {i for i, c in enumerate(colors) if boundary(c, g, h + B)}
    touched = {i for ch in chs if set(ch) & EH for i in ch}
    assert touched <= EH_B
    assert len(EH) <= cap(n, g, h)
    assert len(EH_B) <= cap(n, g, h + B)
    assert sum(boundary(c, g, h) for c in range(g)) == min(g, 2 * h)
    assert sum(boundary(c, g, h + B) for c in range(g)) == min(g, 2 * (h + B))
    # Exact floor formula for the physical fiber of any color.
    for c in range(g):
        root = next(i for i in range(g) if (lam * i) % g == c)
        exact = 0 if root >= n else 1 + (n - 1 - root) // g
        assert colors.count(c) == exact <= ceil_div(n, g)
    COUNTS['geometry_cases'] += 1
    COUNTS['geometry_chains'] += len(chs)
    COUNTS['fiber_checks'] += g
    COUNTS['full_circle_cases'] += 2 * (h + B) >= g
    COUNTS['empty_boundary_cases'] += h == 0
    COUNTS['truncated_chain_cases'] += n % q != 0
    return EH, EH_B, touched


def check_edit(n, g, lam, q, b, h, r, x, y, kind):
    B = b * (r - 1)
    EH = {i for i in range(n) if boundary((lam * i) % g, g, h)}
    hull = {i for i in range(n) if boundary((lam * i) % g, g, h + B)}
    inp = support(x, y)
    assert inp <= EH
    sx, sy = qsort(x, q), qsort(y, q)
    out = support(sx, sy)
    touched = {i for ch in chains(n, q) if set(ch) & inp for i in ch}
    assert out <= touched <= hull
    assert len(out) <= min(n, len(inp) * r, cap(n, g, h + B))
    for d in range(1, n + 3):
        m = ceil_div(n, d) - 1
        ix, iy = inversion_count(x, d), inversion_count(y, d)
        isx, isy = inversion_count(sx, d), inversion_count(sy, d)
        assert abs(iy - ix) <= len(inp) * m
        assert abs(isy - isx) <= len(out) * m
        source_delta, actual_delta = ix - isx, iy - isy
        assert abs(actual_delta - source_delta) <= (len(inp) + len(out)) * m
        capped = (cap(n, g, h) + cap(n, g, h + B)) * m
        target = 2 * (2 * h + B) * ceil_div(n, g) * ceil_div(n, d)
        assert abs(actual_delta) <= abs(source_delta) + capped
        assert capped <= target
        assert abs(actual_delta) <= abs(source_delta) + target
        a, t = divmod(n, d)
        total_pairs = d * a * (a - 1) // 2 + t * a
        assert total_pairs == sum(len(ch) * (len(ch) - 1) // 2
                                  for ch in chains(n, d))
        assert abs(actual_delta) <= total_pairs
        COUNTS['edit_pair_bounds'] += 1
    COUNTS[kind + '_edit_cases'] += 1


def main():
    # Both minimal and inflated R; b and b+g; odd/even moduli; q>N.
    for g in range(1, 14):
        for lam in range(1, g + 1):
            if gcd(lam, g) != 1:
                continue
            for n in range(1, 21):
                for q in range(1, n + 3):
                    b0 = (-lam * q) % g or g
                    for b in (b0, b0 + g):
                        for r in (ceil_div(n, q), ceil_div(n, q) + 2):
                            for h in range(ceil_div(g, 2) + 2):
                                check_geometry(n, g, lam, q, b, h, r)

    # Source indicator bound, tested independently of the edit transfer.
    for g in range(1, 14):
        for lam in range(1, g + 1):
            if gcd(lam, g) != 1:
                continue
            for n in range(1, 23):
                x = source(n, g, lam)
                for q in range(1, n + 3):
                    b = (-lam * q) % g or g
                    r, sx = ceil_div(n, q), qsort(x, q)
                    B = b * (r - 1)
                    for d in range(1, n + 3):
                        if gcd(d, g) != 1:
                            continue
                        bound = (2 * B * ceil_div(n, g) * ceil_div(n, d)
                                 + n * (4 * B + 1) * ceil_div(n, d * g))
                        assert abs(inversion_count(x, d) - inversion_count(sx, d)) <= bound
                        COUNTS['source_pair_bounds'] += 1
                    COUNTS['source_cases'] += 1

    # Exhaust every permutation confined to E_H for these complete small grids.
    for g in range(1, 8):
        for lam in range(1, g + 1):
            if gcd(lam, g) != 1:
                continue
            for n in range(1, 6):
                x = source(n, g, lam)
                for q in range(1, n + 3):
                    b, r = (-lam * q) % g or g, ceil_div(n, q)
                    for h in sorted({0, 1, g // 2, ceil_div(g, 2), g, g + 1}):
                        edited = [i for i in range(n) if boundary((lam * i) % g, g, h)]
                        for vals in permutations(x[i] for i in edited):
                            y = list(x)
                            for i, val in zip(edited, vals):
                                y[i] = val
                            check_edit(n, g, lam, q, b, h, r, x, y, 'exhaustive')

    rng = random.Random(611011)
    for _ in range(400):
        n, g = rng.randrange(1, 81), rng.randrange(1, 42)
        lam = rng.choice([v for v in range(1, g + 1) if gcd(v, g) == 1])
        q = rng.randrange(1, n + 8)
        b = ((-lam * q) % g or g) + g * rng.randrange(3)
        r = ceil_div(n, q) + rng.randrange(3)
        h = rng.randrange(g + 5)
        x = source(n, g, lam)
        edited = [i for i in range(n) if boundary((lam * i) % g, g, h)]
        vals = [x[i] for i in edited]
        rng.shuffle(vals)
        y = list(x)
        for i, val in zip(edited, vals):
            y[i] = val
        check_geometry(n, g, lam, q, b, h, r)
        check_edit(n, g, lam, q, b, h, r, x, y, 'random')

    # Concrete necessity of rounding a real width before using 2H as a count.
    assert sum(boundary(c, 5, 0.2) for c in range(5)) == 1 > 2 * 0.2
    audit = {
        'status': 'PASS', 'date': '2026-10-11',
        'counts': COUNTS,
        'exhaustive_domains': {
            'geometry': '1<=g<=13, coprime 1<=lambda<=g, 1<=N<=20, 1<=q<=N+2; b=b0 or b0+g, R=ceil(N/q) or +2, 0<=H<=ceil(g/2)+1',
            'source': '1<=g<=13, coprime lambda, 1<=N<=22, 1<=q<=N+2, 1<=d<=N+2 with gcd(d,g)=1',
            'edits': '1<=g<=7, coprime lambda, 1<=N<=5, 1<=q<=N+2; H in {0,1,floor(g/2),ceil(g/2),g,g+1}, every E_H-confined permutation, every 1<=d<=N+2',
        },
        'random_seed': 611011,
        'random_scope': '400 deterministic cases with N<=80, g<=41, q<=N+7, inflated R, noncanonical positive b, all d<=N+2',
        'scope': 'Finite tests of geometry, support propagation, integer caps/floors, source indicator bound under gcd(d,g)=1, and fixed-pair transfer. No Lean, spectral/AL3 certification, full-word cost or optimality claim.',
        'verifier_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    output = Path(__file__).with_name('scratch-agent-ordered-q-hull-audit-61.json')
    output.write_text(json.dumps(audit, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps(audit, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
