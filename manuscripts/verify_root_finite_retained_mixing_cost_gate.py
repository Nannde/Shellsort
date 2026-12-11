"""Independent finite-array semigroup certificates and non-d-sorted counterexample.
Never overwrites an agent audit; exact integer verification only.
"""
from pathlib import Path
from itertools import product
from math import ceil
import hashlib
import json
import random


def sorted_at(x, gap):
    return all(x[i] <= x[i + gap] for i in range(max(0, len(x) - gap)))


def insertion(x, gap):
    out = list(x)
    moves = comparisons = 0
    for i in range(gap, len(out)):
        value = out[i]
        j = i
        while j >= gap:
            comparisons += 1
            if out[j - gap] <= value:
                break
            out[j] = out[j - gap]
            moves += 1
            j -= gap
        out[j] = value
    assert sorted_at(out, gap)
    return out, moves, comparisons


def inversion_offsets(x, gap):
    result = set()
    total = 0
    for i in range(len(x)):
        for j in range(i + gap, len(x), gap):
            if x[i] > x[j]:
                result.add((j - i) // gap)
                total += 1
    return result, total


def certify(x, d, p, h, q, s=3, fine=False):
    assert p % d == q % d == 1 and h % d == s % d
    assert all(sorted_at(x, g) for g in (d, p, h))
    A = s * q - h
    assert A > 0
    delta = max(p - q, 0)
    K = sum((j * delta + A - 1) // A for j in range(1, s))
    offsets, inv = inversion_offsets(x, q)
    for t in offsets:
        k, j = divmod(t, s)
        assert k * A < j * (p - q)
    # Check every excluded lag, including lags beyond one residue cycle.
    for t in range(1, (len(x) - 1) // q + 1):
        k, j = divmod(t, s)
        numerator = k * A - j * (p - q)
        assert numerator % d == 0
        if numerator >= 0:
            alpha = numerator // d
            assert t * q == k * h + j * p + alpha * d
            assert sorted_at(x, t * q)
    if fine:
        assert A >= 2 * delta and offsets <= {1, 2}
        assert inv <= 2 * len(x)
    out, moves, comparisons = insertion(x, q)
    assert moves == inv <= K * len(x)
    assert comparisons <= moves + len(x)
    assert all(sorted_at(out, g) for g in (d, p, h))
    return out, moves, comparisons, offsets


def main():
    rng = random.Random(2026101131)
    counts = dict(binary_fine_arrays=0, random_fine_passes=0,
                  coarse_finite_arrays=0, mixed_bands=0,
                  general_residue_finite_arrays=0, missing_d_witnesses=0)
    maximum_offset = 0
    # Full exhaustion of all 4-sorted binary arrays on 24 positions.
    d, n, p, h, q = 4, 24, 9, 7, 5
    chains = [list(range(a, n, d)) for a in range(d)]
    for zeros in product(*(range(len(c) + 1) for c in chains)):
        x = [0] * n
        for chain, cut in zip(chains, zeros):
            for j, i in enumerate(chain):
                x[i] = int(j >= cut)
        x, _, _ = insertion(x, p)
        x, _, _ = insertion(x, h)
        _, _, _, offsets = certify(x, d, p, h, q, fine=True)
        maximum_offset = max(maximum_offset, max(offsets, default=0))
        counts['binary_fine_arrays'] += 1
    bands = []
    for d in (4, 8, 16, 32):
        M = 32 * d
        p0, negative, mixer = M + 1, M - 1, M - d + 3
        gaps = list(range(M - 2*d + 1, M//2, -d))
        assert gaps and mixer > gaps[0]
        for trial in range(12):
            n = 5 * M + 3 * d
            x = list(range(n))
            rng.shuffle(x)
            x, _, _ = insertion(x, d)
            x, _, _ = insertion(x, p0)
            assert sorted_at(x, d)
            W = C = 0
            for g in (negative, mixer):
                offsets, inv = inversion_offsets(x, g)
                assert all(t < 3*d for t in offsets)
                x, moves, comparisons = insertion(x, g)
                assert moves == inv <= (3*d-1)*n
                W += moves; C += comparisons
                assert sorted_at(x, d) and sorted_at(x, p0)
            p = p0
            for q in gaps:
                x, moves, comparisons, offsets = certify(x, d, p, mixer, q, fine=True)
                W += moves; C += comparisons
                p = q
                maximum_offset = max(maximum_offset, max(offsets, default=0))
                counts['random_fine_passes'] += 1
            # Divisible anchors are genuinely inert, also at finite boundaries.
            for g in (3*M//4, M//2):
                before = x[:]
                x, moves, comparisons = insertion(x, g)
                assert x == before and moves == 0
                C += comparisons
            r = len(gaps)
            assert W <= n*(2*r+6*d) and C <= n*(3*r+6*d+4)
            bands.append(dict(d=d, n=n, r=r, moves=W,
                              moves_bound=n*(2*r+6*d), comparisons=C))
            counts['mixed_bands'] += 1
    for d in (8, 16, 32):
        M = 32*d
        p = (17*M//16-1)//d*d+1
        # Largest 3-residue h not exceeding 17M/16.
        h = (17*M//16-3)//d*d+3
        q = M//2+1
        assert 16*max(p,h) <= 17*M
        for trial in range(24):
            n = 8*M+7*d
            x = list(range(n)); rng.shuffle(x)
            for g in (d,p,h): x,_,_=insertion(x,g)
            _, moves, _, offsets = certify(x,d,p,h,q)
            assert offsets <= {1,2,4,5,8} and moves <= 5*n
            counts['coarse_finite_arrays'] += 1
    # Other residues: independently check the general K formula.
    for d in (8,16):
        M = 24*d; p=M+1; q=M//2+1
        for s in range(2,min(d,7)):
            h=M-d+s
            for trial in range(10):
                n=6*M+d
                x=list(range(n)); rng.shuffle(x)
                for g in (d,p,h): x,_,_=insertion(x,g)
                certify(x,d,p,h,q,s=s)
                counts['general_residue_finite_arrays'] += 1
    # The d premise cannot be silently dropped, even for the fine gate.
    d,M,p,h,q=16,512,513,499,481
    target=3*q
    reachable=[False]*(target+1); reachable[0]=True
    for i in range(target+1):
        if reachable[i]:
            for g in (p,h):
                if i+g<=target: reachable[i+g]=True
    x=[int(v) for v in reachable]
    assert sorted_at(x,p) and sorted_at(x,h) and not sorted_at(x,d)
    assert 3*q-h >= 2*(p-q)
    assert x[0]==1 and x[target]==0
    offsets,moves=inversion_offsets(x,q)
    assert 3 in offsets
    distinct=[(len(x)+1)*value+i for i,value in enumerate(x)]
    assert len(set(distinct))==len(distinct)
    rank={value:i for i,value in enumerate(sorted(distinct))}
    distinct=[rank[value] for value in distinct]
    assert sorted_at(distinct,p) and sorted_at(distinct,h)
    assert not sorted_at(distinct,d) and distinct[0]>distinct[target]
    counts['missing_d_witnesses']+=1
    result=dict(all_checks_passed=True, counts=counts, seed=2026101131,
                maximum_fine_offset=maximum_offset, finite_bands=bands,
                missing_d_counterexample=dict(d=d,M=M,p=p,h=h,q=q,
                     n=len(x),inverted_chain_offset=3),
                scope='finite d-sorted input-class certificates; no arbitrary-input/full-original-word upper')
    Path('scratch-root-finite-retained-mixing-cost-gate-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='finite_bands'}))


if __name__=='__main__': main()
