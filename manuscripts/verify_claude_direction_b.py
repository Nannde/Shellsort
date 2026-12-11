"""Checks for claude-direction-b-wide-band-sorted-proof.md (finite sanity only).

Run: python verify_claude_direction_b.py
"""
import itertools
import math
import random
from fractions import Fraction
from math import comb

random.seed(20261028)


def odd_band(lo, hi):
    return [g for g in range(lo, hi) if g % 2 == 1]


def check_monotone_ap_bound(trials=4000):
    """Lemma M: nondecreasing law p on odd integers => P(d|g) <= 1/d + max p."""
    cnt = 0
    for _ in range(trials):
        lo = random.randint(3, 400)
        hi = lo + random.randint(2, 400)
        S = odd_band(lo, hi)
        if not S:
            continue
        raw = sorted(random.random() ** random.choice((0.2, 1, 5)) for _ in S)
        tot = sum(raw)
        p = [Fraction(int(r * 10 ** 6) + 1, 1) for r in raw]
        tot = sum(p)
        p = [v / tot for v in p]
        pmax = max(p)
        for d in range(3, 2 * hi, 2):
            w = sum(pi for g, pi in zip(S, p) if g % d == 0)
            assert w <= Fraction(1, d) + pmax
            cnt += 1
    return cnt


def check_order_statistic_law():
    """Next-largest of a uniform k-subset given the top j: law C(i,m-1)/C(n,m), nondecreasing,
    max mass m/n; verified by exhaustive enumeration of all k-subsets."""
    cnt = 0
    for n in range(3, 13):
        for k in range(1, min(n, 6) + 1):
            subsets = list(itertools.combinations(range(n), k))
            for j in range(0, k):
                # group by top-j prefix
                groups = {}
                for s in subsets:
                    t = sorted(s, reverse=True)
                    groups.setdefault(tuple(t[:j]), []).append(t[j])
                for top, nxt in groups.items():
                    below = (top[-1] if top else n)
                    m = k - j
                    law = {}
                    for v in nxt:
                        law[v] = law.get(v, 0) + 1
                    total = len(nxt)
                    for i in range(below):
                        pr = Fraction(law.get(i, 0), total)
                        assert pr == Fraction(comb(i, m - 1), comb(below, m))
                    seq = [Fraction(comb(i, m - 1), comb(below, m)) for i in range(below)]
                    assert all(a <= b for a, b in zip(seq, seq[1:]))
                    assert max(seq) == Fraction(m, below)
                    cnt += 1
    return cnt


def check_constants():
    b = 64
    D = 2 ** b
    T = D * D
    k, Kp = 4400, 16
    lam = 1 + 8 * k * Kp
    assert lam < 2 ** 20
    delta = Fraction(1, 393)  # t_T = ceil(log2(2T)) = 129
    assert math.ceil(math.log2(2 * T)) == 129
    eps = Fraction(10, D)
    a = Fraction(237 * lam * (4 * b + 10), 2 ** b)
    assert eps + a <= delta / 4
    c = delta / 2
    assert c == Fraction(1, 786)
    # low-transfer sufficiency: (1+1/D)/d <= (1+eps)(1/d - 2/T) for d <= D
    assert (1 + Fraction(1, D)) <= (1 + eps) * (1 - Fraction(2 * D, T))
    # reference noise at t=129 times (1+eps) <= 62
    assert (1 + eps) * Fraction(154 ** 2, 393) <= 62
    kappa = 3792 * lam + 5
    assert kappa < 2 ** 32
    beta_bin = 62 + 393 * kappa ** 2
    assert beta_bin <= 2 ** 74
    Bperm = 2 ** 75
    # threshold H
    H0 = 4 * k * Kp * D * D
    H = 2 ** 147
    assert H0 <= H
    # group contraction
    rho_main = (1 - c) ** (k // 2)
    assert rho_main <= Fraction(1, 16)
    bad = comb(k, k // 2) * Fraction(1, 15) ** (k // 2)
    assert bad < Fraction(1, 10 ** 1000)
    A = 2 ** 90
    group_noise = (k // 2) * Bperm
    assert group_noise <= 2 ** 87
    # invariant: rho*A + noise <= A*(1/2 - 1/H)^2
    assert (rho_main + bad + Fraction(k * k, H)) * A + group_noise <= A * (Fraction(1, 2) - Fraction(1, H)) ** 2
    return True


def gsort_count(x, g):
    W = C = 0
    x = list(x)
    n = len(x)
    for i in range(g, n):
        v = x[i]
        j = i
        while j >= g:
            C += 1
            if x[j - g] > v:
                x[j] = x[j - g]
                j -= g
                W += 1
            else:
                break
        x[j] = v
    return x, W, C


def simulate(Ns=(512, 2048), k=3, reps=20, H=8):
    """Small-k illustration of the wide-band sorted-subset word (not covered by the proof)."""
    out = []
    for N in Ns:
        tot = 0
        for _ in range(reps):
            x = list(range(N))
            random.shuffle(x)
            word = []
            h = (N - 1) // 2
            while h >= H:
                band = odd_band(h, 2 * h)
                word += sorted(random.sample(band, min(k, len(band))), reverse=True)
                h //= 2
            word.append(1)
            assert all(a > b for a, b in zip(word, word[1:]))
            for g in word:
                x, W, C = gsort_count(x, g)
                tot += W + C + (N - g)
            assert x == sorted(x)
        out.append((N, len(word), tot / reps / (N * math.log2(N))))
    return out


if __name__ == "__main__":
    print("monotone AP bound cases:", check_monotone_ap_bound())
    print("order-statistic law groups:", check_order_statistic_law())
    print("constants:", check_constants())
    print("small-k illustration (N, passes, TOTAL/(N log2 N)):", simulate())
    print("ALL CHECKS PASSED")
