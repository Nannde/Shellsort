"""Independent signed quotient ball / actual two-sorted comparison audit.

No frozen verifier imports. This is comparison-only minimax: many free
passes cannot be paid by moves alone. Words and attainers are actual arrays.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path
import json


def fold(e, q):
    d = (e+(q-1)//2)//q
    return (-1 if d % 2 else 1)*(e-q*d), d


def trajectory(e, word):
    digits = []
    cost = 0
    for q in word:
        e, d = fold(e, q)
        digits.append(d)
        cost += abs(d)
    return e, tuple(digits), cost


def signed_ball(p, k):
    return sum(2**j*comb(p, j)*comb(k, j) for j in range(min(p, k)+1))


def inverse(digits, word):
    e = 0
    for d, q in zip(reversed(digits), reversed(word)):
        e = q*d+(-1 if d % 2 else 1)*e
    return e


def actual_source(n, j):
    m, epsilon = divmod(n, 2)
    colors = [1]*j + [r for _ in range(m-j) for r in (0, 1)] + [0]*(j+epsilon)
    assert len(colors) == n
    x = [None]*n
    counts = [0, 0]
    for rank, color in enumerate(colors):
        x[color+2*counts[color]] = rank
        counts[color] += 1
    assert all(x[i] < x[i+2] for i in range(n-2))
    return tuple(x)


def runword(x, word):
    y = list(x)
    w = c = 0
    scans = []
    for q in word:
        stage_c = 0
        for i in range(q, len(y)):
            key = y[i]
            t = i
            while t >= q:
                c += 1
                stage_c += 1
                if y[t-q] < key:
                    break
                y[t] = y[t-q]
                w += 1
                t -= q
            y[t] = key
        assert all(y[i] < y[i+2] for i in range(len(y)-2))
        scans.append(stage_c)
    return tuple(y), w, c, scans


def normalform(word, n):
    out = []
    minimum = n+1
    for q in word:
        if q < n and q % 2 and q < minimum:
            out.append(q)
            minimum = q
    assert out and out[-1] == 1
    return tuple(out)


def main():
    ball_checks = enumerated_vectors = 0
    for p in range(0, 9):
        for k in range(0, 20):
            b = signed_ball(p, k)
            assert b <= 2**k*3**p
            # Rational generating-function coefficient bound with several z.
            for z in (Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)):
                assert b*z**k <= ((1+z)/(1-z))**p
            ball_checks += 1
            if p <= 4 and k <= 4:
                actual = sum(sum(abs(v) for v in vector) <= k
                             for vector in product(range(-k, k+1), repeat=p))
                assert actual == b
                enumerated_vectors += actual

    word_checks = code_checks = actual_runs = scan_checks = 0
    raw_checks = 0
    for n in range(8, 37):
        m = n//2
        M = m//2
        choices = list(range(3, n, 2))
        words = [(1,)]
        for size in range(1, min(3, len(choices))+1):
            words.extend(tuple(sorted(c, reverse=True))+(1,)
                         for c in combinations(choices, size))
        words += [tuple(reversed(choices))+(1,),
                  tuple(sorted(set([q for q in (1,3,9,27) if q < n]), reverse=True))]
        for word in words:
            paid = tuple(q for q in word if q <= m)
            p = len(paid)
            codes = []
            fees = []
            for e in range(1, M+1):
                final, digits, fee = trajectory(e, word)
                assert final == 0
                assert inverse(digits, word) == e
                assert all(d == 0 for d, q in zip(digits, word) if q > m)
                projected = tuple(d for d, q in zip(digits, word) if q <= m)
                assert inverse(projected, paid) == e
                codes.append(projected)
                fees.append(fee)
                code_checks += 1
            K = max(fees)
            assert len(set(codes)) == M
            assert M <= signed_ball(p, K) <= 2**K*3**p
            j = 1+fees.index(K)
            x = actual_source(n, j)
            y, w, c, scans = runword(x, word)
            fullfees = [trajectory(e, word)[2] for e in range(1, m+1)]
            predicted = sum(fullfees[:j])+(m-j)*fullfees[j-1]
            assert w == predicted and w >= (m-M)*K
            assert c >= m*p and c >= (m-M)*K
            # Fully integer certificate giving C >= m log(M)/log(12).
            # K<=2C/m and p<=C/m; raise M<=2^K 3^p to power m.
            assert M**m <= 12**c
            assert y == tuple(range(n))
            for q, stage_c in zip(word, scans):
                if q <= m:
                    assert stage_c >= n-q >= m
                    scan_checks += 1
            actual_runs += 1
            word_checks += 1
            if n <= 15:
                # Odd increases/repetitions and even passes are actual noops
                # under retained sortedness; raw word comparisons only rise.
                raw = tuple(r for q in word for r in (q, q, q+2, 2*q))
                assert normalform(raw, n) == word
                yr, wr, cr, _ = runword(x, raw)
                assert yr == y and wr == w and cr >= c
                raw_checks += 1
        if n % 6 == 0:
            print(f'N={n}: signed-ball injection and same-input actual scans passed', flush=True)

    # Dyadic barrier recurrence lower is analytic; integer shape checks verify
    # the exact level accounting and arity drop count used in its statement.
    barrier_rows = []
    for H in (16, 32, 64, 128, 256, 512):
        drops = {
            'binary': lambda h: 1,
            'polylog': lambda h: max(1, h.bit_length()-1),
            'loglog_square': lambda h: max(1, (h.bit_length()-1)**2),
        }
        for kind, drop in drops.items():
            h = H
            paid_height = top_levels = 0
            while h > 0:
                paid_height += h
                if h >= H//2:
                    top_levels += 1
                h -= min(h, drop(h))
            assert paid_height >= top_levels*(H//2)
            barrier_rows.append(dict(H=H, kind=kind, sum_height=paid_height,
                                     top_half_levels=top_levels))
    result = dict(signed_ball_formula_and_generating_bound_checks=ball_checks,
                  explicitly_enumerated_small_ball_vectors=enumerated_vectors,
                  normalized_word_checks=word_checks, injective_actual_edge_codes=code_checks,
                  actual_same_source_runs=actual_runs, actual_scan_checks=scan_checks,
                  raw_order_repeat_even_word_checks=raw_checks,
                  dyadic_barrier_accounting=barrier_rows,
                  passed=True,
                  scope='Two-sorted universal fixed-word comparison optimum Theta(N log N), using old scalar-fold injection with sharp signed-ball counting. Completed even-barrier consequences only; no arbitrary-input matching or move-only optimum.')
    Path('scratch-root-two-sorted-signed-ball-scan-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k != 'dyadic_barrier_accounting'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
