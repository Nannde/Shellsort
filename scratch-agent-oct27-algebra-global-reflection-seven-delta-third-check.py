"""Independent RF audit: exact parents, depth-two kernel, literal arrays."""
from heapq import heappop, heappush
from pathlib import Path
from random import Random
import json
import math


def ceil_cuberoot(x):
    lo, hi = 0, 1
    while hi**3 < x:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**3 >= x:
            hi = mid
        else:
            lo = mid
    return hi


def apery(H, generators):
    infinity = 1 + H * max(generators)
    w = [infinity] * H
    w[0] = 0
    queue = [(0, 0)]
    while queue:
        d, r = heappop(queue)
        if d != w[r]:
            continue
        for g in generators:
            nd = d + g
            s = nd % H
            if nd < w[s]:
                w[s] = nd
                heappush(queue, (nd, s))
    return w


def held(w, x):
    return x >= w[x % len(w)]


def insert_pass(a, gap):
    moves = compares = scans = 0
    touched = [0] * len(a)
    if gap >= len(a):
        return moves, compares, scans, touched
    for i in range(gap, len(a)):
        scans += 1
        j = i
        while j >= gap:
            compares += 1
            if a[j-gap] <= a[j]:
                break
            x, y = a[j-gap], a[j]
            touched[x] += 1
            touched[y] += 1
            a[j-gap], a[j] = y, x
            moves += 1
            j -= gap
    return moves, compares, scans, touched


def main():
    rng = Random(271029)
    counts = dict(parameter_cases=0, parent_checks=0, helper_parent_checks=0,
                  actual_inputs=0, executed_passes=0, moves=0,
                  comparisons=0, scans=0, skipped_helpers=0)
    records = []
    for h in range(8, 13):
        H = 1 << h
        C0 = H * (H - 1)
        c = 1
        w = apery(H, [H, H+1])
        generators = [H, H+1]
        modules = []
        for row, coeff in enumerate((c, (-c) % H)):
            row_gaps = []
            for v in reversed(range(h)):
                residue = (coeff * (1 << v)) % H
                q = 1 << v
                g = H*q + residue
                if row == 0:
                    assert g == (H+1)*(1 << v)
                else:
                    # Reflected row uses the envelope A_v exactly.
                    q = ceil_cuberoot(1000 * (1 << (h + 2*v)))
                    g = H*q + residue
                    far = ((-1) * (1 << (v+2))) % H if v+2 < h else 0
                    old = (1 << v) % H
                    k = (7*residue - old - 2*far) // H
                    assert k >= -2
                    assert 7*g >= w[old % H] + 2*w[far % H]
                assert 2*g >= w[2*g % H], (h,row,v,g,w[2*g % H])
                counts['parent_checks'] += 2
                row_gaps.append(g)
                modules.append((g, row))
                generators.append(g)
                w = apery(H, generators)
            c = coeff
        # Verify each requested g with the exact state immediately before it
        # by replaying, then compile only 3g,g where non-vacuous.
        w = apery(H, [H, H+1])
        gens = [H, H+1]
        for g, row in modules:
            assert held(w, 2*g)
            assert held(w, 7*g)
            counts['parent_checks'] += 2
            # The c=1 row is already present as positive multiples of H+1;
            # only the reflected row is compiled into additional helpers.
            if row == 0:
                continue
            for helper in (3*g, g):
                before = held(w, helper)
                if before:
                    counts['skipped_helpers'] += 1
                    continue
                if helper == 3*g:
                    assert held(w, 6*g) and held(w, 9*g)
                else:
                    assert held(w, 2*g) and held(w, 3*g)
                counts['helper_parent_checks'] += 2
                gens.append(helper)
                w = apery(H, gens)
                counts['executed_passes'] += 1
            assert held(w, g)
        # Physical checks on independent arrays; all true parent tests above
        # are arithmetic and independent of the literal input.
        if h <= 9:
            n = 20 * H * ceil_cuberoot(H)
            a = list(range(n))
            rng.shuffle(a)
            for entry_gap in (H, H+1):
                moves, compares, scans, touched = insert_pass(a, entry_gap)
                counts['moves'] += moves
                counts['comparisons'] += compares
                counts['scans'] += scans
            for g, row in modules:
                if row == 0:
                    continue
                for helper in (3*g, g):
                    moves, compares, scans, touched = insert_pass(a, helper)
                    assert max(touched, default=0) <= 1
                    assert moves <= n // 2
                    assert moves + compares + scans <= 3*n
                    counts['moves'] += moves
                    counts['comparisons'] += compares
                    counts['scans'] += scans
            counts['actual_inputs'] += 1
        counts['parameter_cases'] += 1
        records.append(dict(h=h, modules=len(modules), conductor=max(w)-H+1,
                            max_gap=max(g for g, row in modules)))
    result = dict(scope='new RF t=2/L=7 delta=1/3 branch only', counts=counts,
                  records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
