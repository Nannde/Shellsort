"""Actual-exchange additive-support-length potential, not a worst-cost oracle.

Uses exact rational coefficients. No frozen verifier or laboratory is run.
The uniform sparse-sumset cap is analytic; this file checks local accounting.
"""
from fractions import Fraction
from random import Random
import json


def support_lengths(n, support):
    support = set(support)
    assert 1 in support
    ds = [0] + [n + 1] * (n - 1)
    for h in range(1, n):
        ds[h] = 1 + min(ds[h - g] for g in support if g <= h)
    return ds


def weights(n, support, epsilon, eta=None):
    eta = epsilon if eta is None else eta
    assert 0 < epsilon < 1 and 0 < eta < 1 - epsilon
    ds = support_lengths(n, support)
    return [Fraction(0)] + [(1 - epsilon) ** ds[h] - eta
                            for h in range(1, n)]


def potential(x, ws):
    return sum((ws[j-i] for i in range(len(x))
                for j in range(i+1, len(x)) if x[i] > x[j]), Fraction(0))


def pratt_support(n):
    s = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            s.add(b)
            b *= 3
        a *= 2
    return s


def cap_exponent(epsilon, eta=None):
    """Uniform cap M=2**B for support count <= (1+floor(log2 t))**2.

    Fresh missing summand pairs are chosen only in the proof. They need not
    be enumerated out to the usually enormous but finite constant M.
    """
    eta = epsilon if eta is None else eta
    assert 0 < epsilon < 1 and 0 < eta < 1 - epsilon
    beta = 1 - epsilon
    L = 0
    while beta ** (L + 1) > eta / 2:
        L += 1
    copies = (Fraction(2) / eta).__ceil__()
    B = max(4 * L + 4, 16)
    while (8 * copies + 8) * ((B + 1) ** 2 + 1) ** L > 2 ** B:
        B *= 2
    return dict(sumset_depth=L, copies=copies, log2_cap_M=B)


def check_history(src, word, epsilon, eta=None):
    eta = epsilon if eta is None else eta
    s = set(word)
    assert 1 in s
    ws = weights(len(src), s, epsilon, eta)
    x = list(src)
    start = potential(x, ws)
    drop = Fraction(0)
    moves = excess = inside_total = 0
    for g in word:
        for j in range(g, len(x)):
            t = j
            while t >= g and x[t-g] > x[t]:
                i = t-g
                hi, lo = x[i], x[t]
                delta = hi-lo
                inside = sum(lo < x[z] < hi for z in range(i+1, t))
                before = potential(x, ws)
                x[i], x[t] = x[t], x[i]
                actual = before - potential(x, ws)
                bound = (1-epsilon-eta
                         - epsilon * (delta-1-inside) - 2*eta*inside)
                assert actual >= bound, (src, g, i, t, actual, bound)
                if eta == epsilon:
                    assert actual >= 1-2*epsilon*delta
                drop += actual
                moves += 1
                excess += delta-1
                inside_total += inside
                t -= g
    assert x == sorted(src)
    assert drop == start
    assert ((1-epsilon-eta)*moves
            <= start + epsilon*(excess-inside_total) + 2*eta*inside_total)
    return moves


if __name__ == '__main__':
    rng = Random(1910202607)
    count = total = 0
    for n in range(2, 18):
        for _ in range(40):
            s = sorted(pratt_support(n))
            word = s + rng.choices(s, k=3)
            rng.shuffle(word)
            word.append(1)
            src = rng.sample(range(n), n)
            epsilon = Fraction(1, rng.choice((8, 12, 16)))
            eta = rng.choice((epsilon, epsilon*epsilon))
            total += check_history(src, word, epsilon, eta)
            count += 1
    print(json.dumps(dict(histories=count, actual_exchanges=total,
                          local_and_whole_identity='PASS',
                          cap_examples={str(k):cap_exponent(Fraction(1,4*k))
                                        for k in (1,2,4,8,16)})))
