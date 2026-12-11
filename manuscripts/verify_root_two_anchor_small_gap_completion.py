"""Exact audit of a uniform all-completion lower after consecutive anchors.

General proof uses the registered all-k source and the elementary exact
ordinary-inversion drop of a successful gap exchange. No optimization or
old verifier import. The result is conditional, not all-word complexity.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import random
from math import isqrt


def inversions(x):
    return sum(a > b for i, a in enumerate(x) for b in x[i+1:])


def standardize(raw):
    order = {a: i for i, a in enumerate(sorted(raw))}
    assert len(order) == len(raw)
    return tuple(order[a] for a in raw)


def source(k, n):
    base = k*(n//k)
    raw = [k*(i//k)-(k-1)*(i % k) for i in range(base)]
    return tuple(list(standardize(raw))+list(range(base, n)))


def semigroup_member(g, k):
    a, b = divmod(g, k)
    return a >= b


def insertion_exchange(x, word, k, cap):
    a = list(x)
    total = total_drop = exchanges = inert_passes = 0
    for q in word:
        assert q <= cap or semigroup_member(q, k)
        old = tuple(a)
        assert all(a[i] < a[i+h] for h in [k, k+1] for i in range(max(0, len(a)-h)))
        if semigroup_member(q, k):
            assert all(a[i] < a[i+q] for i in range(max(0, len(a)-q)))
        w = 0
        # Adjacent chain exchanges give the same full pass as insertion shifts.
        for i in range(q, len(a)):
            j = i
            while j >= q and a[j-q] > a[j]:
                left, right = j-q, j
                hi, lo = a[left], a[right]
                inside = sum(lo < a[t] < hi for t in range(left+1, right))
                drop = 1+2*inside
                assert 1 <= drop <= 2*q-1
                if len(a) <= 90:
                    before_inv = inversions(a)
                a[left], a[right] = a[right], a[left]
                if len(a) <= 90:
                    assert before_inv-inversions(a) == drop
                assert q <= cap
                total_drop += drop
                exchanges += 1
                w += 1
                j -= q
        if semigroup_member(q, k):
            assert tuple(a) == old and w == 0
            inert_passes += 1
        total += w
        assert all(a[i] < a[i+h] for h in [k, k+1] for i in range(max(0, len(a)-h)))
    assert total_drop == inversions(x)-inversions(a)
    assert total_drop <= (2*cap-1)*total
    return tuple(a), total, exchanges, inert_passes


def main():
    rng = random.Random(340061)
    formulas = lower_checks = histories = actual_swaps = inert_passes = 0
    rows = []
    for k in range(2, 18):
        for n in [2*k*k, 2*k*k+1, 3*k*k+k-1]:
            x = source(k, n)
            base = k*(n//k)
            initial = inversions(x)
            exact = F(base*(k*k-1), 6)-F(k*(k*k-1)*(k-2), 24)
            assert initial == exact
            assert initial >= F(n*(k*k-1), 16)
            assert all(x[i] < x[i+h] for h in [k, k+1] for i in range(n-h))
            formulas += 1
            for cap in sorted({1, max(1, k//2), k-1}):
                # Includes arbitrary order, repeats, inert large semigroup gaps.
                words = [[cap, 1], list(range(cap, 0, -1))]
                words.append([rng.randrange(1, cap+1) for _ in range(5)]+[1])
                if n <= 350:
                    words.append([k+1, cap, 2*k, cap, k, 1, k+1, 1])
                for word in words:
                    out, w, swaps, inerts = insertion_exchange(x, word, k, cap)
                    assert out == tuple(range(n))
                    assert w >= F(initial, 2*cap-1)
                    assert w >= F(n*(k*k-1), 16*(2*cap-1))
                    if cap == k-1:
                        assert w >= F(n*k, 32)
                    histories += 1
                    actual_swaps += swaps
                    inert_passes += inerts
                    lower_checks += 1
            if k in [2, 3, 4, 8, 16] and n == 2*k*k:
                rows.append(dict(k=k, n=n, inversionReserve=initial,
                                 cap=k-1, certifiedLower=str(F(initial, 2*k-3)),
                                 coarseUniformLower=str(F(n*k, 32))))
    # Exact large-integer parameter checks, no arrays needed here.
    for k in [2, 3, 7, 32, 127, 1024, 2**64, 2**256]:
        for multiplier in [2, 3, 7, 31]:
            for remainder in [0, 1, k-1]:
                n = multiplier*k*k+remainder
                base = k*(n//k)
                reserve = F(base*(k*k-1), 6)-F(k*(k*k-1)*(k-2), 24)
                assert reserve >= F(n*(k*k-1), 16)
                assert F(n*(k*k-1), 16*(2*k-3)) >= F(n*k, 32)
                lower_checks += 1
    backbone = []
    for n in [32, 33, 53, 63, 64, 95, 127, 128, 255, 256, 511, 512, 1023, 1024, 2048]:
        ceiling = isqrt(n//2)+1
        m = 1 << (ceiling.bit_length()-1)
        k = m-1
        assert 2*k*k <= n and (6*k)**2 >= n
        gaps = {1}
        value = 2
        while value-1 < n:
            if value < n:
                gaps.add(value)
            gaps.add(value-1)
            value *= 2
        word = sorted(gaps, reverse=True)
        cap = k-1
        assert all(q <= cap or semigroup_member(q, k) for q in word)
        assert all(semigroup_member(q, k) for q in word if q >= k)
        x = source(k, n)
        out, w, swaps, inerts = insertion_exchange(x, word, k, cap)
        assert out == tuple(range(n))
        assert w >= F(n*k, 32)
        assert (192*w)**2 >= n**3
        backbone.append(dict(n=n, anchor=m, k=k, moves=w,
                             prefixInertPasses=inerts, lower=str(F(n*k, 32))))
        histories += 1
        actual_swaps += swaps
        inert_passes += inerts
    for exponent in range(5, 513):
        for n in [2**exponent, 2**exponent+1, 2**(exponent+1)-1]:
            ceiling = isqrt(n//2)+1
            m = 1 << (ceiling.bit_length()-1)
            k = m-1
            assert 2*k*k <= n and (6*k)**2 >= n
            lower_checks += 1
    result = dict(scope='All words in a consecutive-anchor conditional class; not arbitrary global Shellsort.',
                  sourceFormulaChecks=formulas, lowerChecks=lower_checks,
                  actualSameInputHistories=histories, successfulExchangeChecks=actual_swaps,
                  actualInertSemigroupPasses=inert_passes, examples=rows,
                  universalBound='W >= N*(k^2-1)/(16*(2G-1)) for N>=2k^2',
                  descendingBelowAnchorBound='W >= N*k/32 when G<=k-1',
                  dyadicBackbone=backbone,
                  backboneBound='W >= N^(3/2)/192 for N>=32; dyadic/-1 gaps only')
    Path('scratch-root-two-anchor-small-gap-completion-audit.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
