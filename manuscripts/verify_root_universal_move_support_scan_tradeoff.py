"""Independent finite checks for the order-free move/support/scan law.

No old verifier/constructor import. Writes only this verifier's own audit.
Finite checks supplement analytic reuse of sections370/372.
"""
from pathlib import Path
from fractions import Fraction
from math import isqrt, prod
import json
import random


def packing_length(N, A):
    L = 0
    power = 16 * A
    while power <= N:
        L += 1
        power *= A
    return L


def active_data(S, d, A):
    head = [g for g in S if d < g <= d * (A // 2) and g % d]
    bins = [(A + (g - 1) // d - 1) // ((g - 1) // d) for g in head]
    return head, bins, prod(bins)


def inversions(x):
    if len(x) <= 1:
        return list(x), 0
    m = len(x) // 2
    left, a = inversions(x[:m])
    right, b = inversions(x[m:])
    out = []
    i = j = 0
    count = a + b
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1; count += len(left) - i
    return out + left[i:] + right[j:], count


def pass_cost(x, g):
    x = list(x)
    W = C = 0
    for i in range(g, len(x)):
        j = i
        while j >= g:
            C += 1
            if x[j - g] < x[j]:
                break
            x[j], x[j - g] = x[j - g], x[j]
            W += 1; j -= g
    assert C >= len(x) - g
    return x, W, C


def finite_source(N, d, A, E):
    head, bins, L = active_data(E, d, A)
    assert d >= 16 * L and N >= d * A
    seen = {}
    for z in range(L + 1):
        box = tuple(b * ((z * g) % d) // d for g, b in zip(head, bins))
        if box in seen:
            u = z - seen[box]
            break
        seen[box] = z
    else:
        raise AssertionError('Pigeonhole collision missing')
    F = [A * min((u * r) % d, d - (u * r) % d) // d for r in range(d)]
    total = sum(F)
    raw = [i + d * F[i % d] - total for i in range(N)]
    assert len(set(raw)) == N
    for g in E:
        assert all(raw[i] < raw[i + g] for i in range(N - g))
    order = {v: i for i, v in enumerate(sorted(raw))}
    x = [order[v] for v in raw]
    _, I = inversions(x)
    assert 8192 * I >= N * d * A
    return x, I, L, u


def main():
    rng = random.Random(373061)
    endpoints = local_implications = packing_checks = inversion_checks = 0
    rational_checks = 0
    for A in [32, 33, 47, 64, 101]:
        for d in range(16, 128):
            N = d * A
            endpoint = d * (A // 2)
            S = {1, d, d + 1, 2*d, endpoint, endpoint + 1, N - 1}
            S.update(rng.randrange(1, N) for _ in range(20))
            H, bins, L = active_data(S, d, A)
            reference = {g for g in S if 1 <= (g-1)//d < A//2 and g % d}
            assert set(H) == reference
            assert d not in H and endpoint not in H and endpoint + 1 not in H
            assert d + 1 in H and 2*d not in H
            assert all(2 <= b <= A for b in bins)
            assert L <= A ** len(H)
            endpoints += 1
            if 16 * A ** len(H) <= d:
                assert 16 * L <= d
            if 16 * L > d:
                assert 16 * A ** len(H) > d
            local_implications += 1

    selected_rows = []
    for A in [32, 33, 64, 32768, 32769, 65536]:
        for L in range(0, 13):
            N = 16 * A ** L
            assert packing_length(N, A) == L
            if L:
                assert packing_length(N - 1, A) == L - 1
            # Sparse supports saturate selected-window counts only. No upper
            # bound or certificate failure at EVERY other threshold is claimed.
            S = {1}
            all_heads = set()
            previous_upper = 0
            for j in range(L):
                d = 16 * A ** j
                S.update(d + offset for offset in range(1, j + 2))
                H, bins, product = active_data(S, d, A)
                assert len(H) == j + 1
                assert product == A ** (j + 1) and 16 * product > d
                assert d * A <= N
                assert previous_upper < d
                assert not all_heads.intersection(H)
                assert all(g * 2 <= N for g in H)
                all_heads.update(H)
                previous_upper = d * (A // 2)
                packing_checks += 1
                # Independently enumerate every smaller count at this scale:
                # it would admit the sufficient common-source certificate.
                for r in range(j + 1):
                    assert 16 * A ** r <= d
                    local_implications += 1
            assert len(all_heads) == L * (L + 1) // 2
            selected_rows.append(dict(A=A, L=L, requiredHeads=len(all_heads),
                                      scope='Selected thresholds only, no move upper'))

    for s in range(10001):
        t = (isqrt(8 * s + 1) - 1) // 2
        assert t*(t+1)//2 <= s < (t+1)*(t+2)//2
        assert t*t <= 2*s
        inversion_checks += 1
    for U in [Fraction(1), Fraction(32769, 32768), Fraction(7, 3),
              Fraction(1000001, 999), Fraction(10**12, 7)]:
        scaled = 32768 * U
        A = (scaled.numerator + scaled.denominator - 1)//scaled.denominator
        assert 32768 * U <= A <= 32769 * U
        assert Fraction(A, 16384) >= 2 * U
        for d in range(16, 1024):
            assert Fraction(d*A, 8192*(2*d-3)) > Fraction(A, 16384)
            rational_checks += 1

    actual_rows = []
    moves = comparisons = passes = inert = held = 0
    for A in [32, 33, 47, 64]:
        d = 256
        N = d*A
        E = {d, (A//3)*d + d//3, (A//2-1)*d + d//5,
             (A//2)*d, (A//2)*d + 1, N - 1}
        x, I, L, u = finite_source(N, d, A, E)
        small = {1, 2, d//3, d//2, d-1}
        middle = sorted(E | small)
        rng.shuffle(middle)
        # Gap d-1 traverses all residues, so a nonconstant periodic triangle
        # has an actual inversion here even if d/2 has exact-zero phase.
        word = [d-1] + middle + [d, d-1, 1]
        cur = x
        W = C = 0
        for index, g in enumerate(word):
            cur, w, c = pass_cost(cur, g)
            if index == 0:
                assert w > 0
            if g >= d:
                assert w == 0
                inert += 1
            for q in E:
                assert all(cur[i] < cur[i+q] for i in range(N-q))
                held += 1
            W += w; C += c; passes += 1
        assert cur == list(range(N))
        assert (2*d-3)*W >= I and 8192*(2*d-3)*W >= N*d*A
        assert C >= sum(N-g for g in word)
        assert C >= sum(N-g for g in set(word))
        moves += W; comparisons += C
        actual_rows.append(dict(N=N, d=d, A=A, product=L, character=u,
                                word=word, inversions=I, moves=W, comparisons=C))

    audit = dict(scope='Exact support/scan implications and finite source checks; '
                      'all-N source existence reused from370/372; no average lower.',
                 leanVerified=False, endpointCases=endpoints,
                 localCountImplications=local_implications,
                 selectedWindowChecks=packing_checks,
                 triangularInverseChecks=inversion_checks,
                 rationalCeilingChecks=rational_checks,
                 finiteWholeHistories=len(actual_rows), actualPasses=passes,
                 inertLargePasses=inert, heldOrderChecks=held,
                 actualMoves=moves, actualComparisons=comparisons,
                 selectedWindowSupports=selected_rows, actualRows=actual_rows)
    Path('scratch-root-universal-move-support-scan-tradeoff-audit.json').write_text(
        json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items()
                      if k not in ['selectedWindowSupports', 'actualRows']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
