"""Literal ordinary histories for the dual (complete ternary-row) obstruction.

Independent insertion kernel; no frozen/candidate/periodic operator imports.
Analytic asymptotic bounds are proved in RT8--9, not inferred here.
"""
from pathlib import Path
from random import Random
from math import isqrt, prod
import json


def run(x, gap):
    moves = comparisons = 0
    for root in range(gap, len(x)):
        key = x[root]
        j = root
        while j >= gap:
            comparisons += 1
            if x[j-gap] < key:
                break
            x[j] = x[j-gap]
            moves += 1
            j -= gap
        x[j] = key
    return moves, comparisons, max(0, len(x)-gap)


def original(n, top):
    height = 3*(top//6)
    raw = [i + (height, 0, -height)[i % 3] for i in range(n)]
    order = sorted(range(n), key=raw.__getitem__)
    assert len(set(raw)) == n
    ranks = [0]*n
    for r, i in enumerate(order):
        ranks[i] = r
    return ranks, raw, height


def records(n, word):
    virtual = 1 << (isqrt(n).bit_length()-1)
    top = virtual
    result = []
    # Until reaching the virtual top, all power-of-two requests are inert
    # on any witness used here. Include a possible equal first request.
    started = False
    for t, g in enumerate(word):
        if g % 3 == 0:
            continue
        assert g & (g-1) == 0
        if g > top or (started and g == top):
            continue
        result.append((t, top, g, top//g))
        top = g
        started = True
    assert top == 1
    assert prod(r[3] for r in result) == virtual
    return virtual, result


def check(n, word, mask, thin):
    virtual, recs = records(n, word)
    target_index, top, gap, ratio = max(recs, key=lambda r: r[3])
    x, raw, height = original(n, top)
    saved = x[:]
    assert all(x[i] < x[i+3] for i in range(n-3))
    # Explicit protected pair bank; no periodic-to-finite extrapolation.
    residue = (2*pow(gap, -1, 3)) % 3
    offsets = [k for k in range(residue, 2*height//gap+1, 3)
               if k*gap < 2*height]
    starts = list(range(0, n-top, 3))
    bank = len(starts)*len(offsets)
    for i in starts:
        for k in offsets:
            assert i+k*gap < n
            assert x[i] > x[i+k*gap]
    assert 36*bank >= n*max(0, ratio-9)
    fees = []
    for t, g in enumerate(word):
        w, c, s = run(x, g)
        if t < target_index:
            assert w == 0 and x == saved
        if g % 3 == 0:
            assert w == 0
        if t == target_index:
            assert w >= bank
        assert all(x[i] < x[i+3] for i in range(n-3))
        fees.append((w, c, s))
    assert x == list(range(n))
    totals = [sum(f[k] for f in fees) for k in range(3)]
    assert totals[1] >= totals[0] and totals[1] >= totals[2]
    return dict(n=n, retained_rows=sorted(mask), incomplete_rows=thin,
                virtual_top=virtual, record_count=len(recs),
                selected_top=top, selected_gap=gap, largest_ratio=ratio,
                raw_height=height, protected_pairs=bank,
                prefix_inert_passes=target_index, passes=len(word),
                target_moves=fees[target_index][0], moves=totals[0],
                comparisons=totals[1], scans=totals[2])


def axes_gaps(n):
    result = {1} if n > 1 else set()
    for base in [2, 3]:
        q = base
        while q < n:
            result.add(q)
            q *= base
    return sorted(result, reverse=True)


def axes_case(n, rng=None):
    g = 1 << ((isqrt(n)//4).bit_length()-1)
    p = 1
    while p <= g:
        p *= 3
    d = 2*g
    inv = pow(p, -1, d)
    raw = [i-(p-1)*((inv*i) % d) for i in range(n)]
    assert len(set(raw)) == n
    x = [0]*n
    for rank, i in enumerate(sorted(range(n), key=raw.__getitem__)):
        x[i] = rank
    assert all(x[i] < x[i+d] for i in range(n-d))
    assert all(x[i] < x[i+p] for i in range(n-p))
    # Count a conservative set of complete periods of protected starts.
    starts = (n-p*g)//d*g
    bank = starts*((p-1)//2)
    assert 8*bank >= n*(p-1)
    if rng is not None:
        rng.shuffle(x)
    original = x[:]
    W = C = S = target = 0
    prefix = 0
    for q in axes_gaps(n):
        if q & (q-1) == 0:
            parent = 1
            while parent <= q:
                parent *= 3
            certificate = n*((parent-1)//2)
            own_parent = 2*q
        else:
            parent = 1
            while parent <= q:
                parent *= 2
            certificate = n*(parent-1)
            own_parent = 3*q
        assert all(x[i] < x[i+parent] for i in range(n-parent))
        assert all(x[i] < x[i+own_parent] for i in range(n-own_parent))
        quotient, rem = divmod(n, q)
        absolute = q*quotient*(quotient-1)//2 + rem*quotient
        w, c, s = run(x, q)
        assert w <= min(absolute, certificate)
        if rng is None and q > g:
            assert w == 0 and x == original
            prefix += 1
        if q == g:
            target = w
            if rng is None:
                assert w >= bank
        W += w; C += c; S += s
    assert x == list(range(n))
    return dict(n=n, random_original=rng is not None, selected_gap=g,
                other_parent=p, period=d, protected_pairs=bank,
                inert_prefix_passes=prefix, target_moves=target,
                passes=len(axes_gaps(n)), moves=W, comparisons=C, scans=S)


def main():
    rng = Random(281138)
    rows = []
    for n in [65, 127, 256, 513, 1025, 2049, 4097]:
        limit = (n-1).bit_length()
        masks = [{0}, set(range(limit)), set(range(0, limit, 2)),
                 set(range(0, limit, 3))]
        masks += [{0} | {a for a in range(1, limit) if rng.randrange(2)}
                  for _ in range(6)]
        for mask in masks:
            all_gaps = set()
            for a in mask:
                g = 1 << a
                while g < n:
                    all_gaps.add(g)
                    g *= 3
            for mode in range(3):
                word = sorted(all_gaps, reverse=True)
                if mode == 2:
                    word = [g for g in word if g % 3 or rng.randrange(4) == 0]
                if mode:
                    rng.shuffle(word)
                    word += [rng.choice(word) for _ in range(3)]
                rows.append(check(n, word, mask, mode == 2))
    # Direct finite bank audit isolates all Q/q ratios, including small Q.
    banks = []
    for n in [17, 31, 64, 127, 256, 513, 1024]:
        for a in range((n//2).bit_length()):
            top = 1 << a
            if top > n//2:
                continue
            for b in range(a+1):
                g = 1 << b
                x, raw, height = original(n, top)
                assert all(raw[i] < raw[i+top] for i in range(n-top))
                w, c, s = run(x, g)
                assert 36*w >= n*max(0, top//g-9)
                banks.append((n, top, g, w))
    axes = [axes_case(n) for n in [256, 511, 1024, 2049, 4096, 8193, 32769]]
    axes += [axes_case(n, rng) for n in [256, 511, 1024] for _ in range(4)]
    result = dict(status="passed", complete_histories=len(rows),
                  actual_passes=sum(r['passes'] for r in rows),
                  inert_prefix_passes=sum(r['prefix_inert_passes'] for r in rows),
                  protected_pairs=sum(r['protected_pairs'] for r in rows),
                  isolated_bank_cases=len(banks), histories=rows,
                  axis_histories=len(axes), axis_actual_passes=sum(a['passes'] for a in axes),
                  axis_results=axes)
    out = Path(__file__).with_suffix('.json')
    out.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in ['histories', 'axis_results']}))


if __name__ == '__main__':
    main()
