"""Independent numeric checks for the from-scratch proof in
claude-independent-average-nlogn-proof.md (not a substitute for the proof).

Written from scratch; does not import or reuse any project verifier.
Run: python verify_claude_independent_avg_nlogn.py
"""
import itertools
import math
import random
from fractions import Fraction

random.seed(20261028)


def gsort(x, g):
    y = list(x)
    for r in range(g):
        y[r::g] = sorted(y[r::g])
    return y


def binary_moment(x):
    # number of inversions (1 before 0); LOW = 0
    ones = 0
    inv = 0
    for v in x:
        if v == 1:
            ones += 1
        else:
            inv += ones
    return inv


def L_ell(x, ell):
    return sum(1 for i in range(len(x) - ell) if x[i] > x[i + ell])


def check_lemma_A_monotone(nmax=12):
    """Lemma A: L_ell(S_k y) <= L_ell(y) for all binary y, ell, k."""
    cnt = 0
    for n in range(2, nmax + 1):
        for bits in itertools.product((0, 1), repeat=n):
            for k in range(1, n):
                y = gsort(bits, k)
                for ell in range(1, n):
                    assert L_ell(y, ell) <= L_ell(bits, ell), (bits, k, ell)
                    cnt += 1
    return cnt


def moment_formula(x, g):
    """M(S_g x) via residue counts: (g/2) sum b_r^2 + sum c_r b_r (Lemma B)."""
    n = len(x)
    tau = x.count(0)
    # shifted coordinate i' = i - tau; residues taken on original index
    num = Fraction(0)
    for r in range(g):
        chain = list(range(r, n, g))
        c = sum(1 for p in chain if x[p] == 0)
        p_r = sum(1 for p in chain if p < tau)
        b = c - p_r
        s = chain[0] - tau if chain else 0
        coef = Fraction(s + g * p_r) - Fraction(g, 2)
        assert -Fraction(g, 2) <= coef < Fraction(g, 2)
        num += Fraction(g, 2) * b * b + coef * b
    return num


def check_lemma_B(trials=3000):
    cnt = 0
    for _ in range(trials):
        n = random.randint(2, 40)
        x = [random.randint(0, 1) for _ in range(n)]
        for g in range(1, n + 2):
            assert moment_formula(x, g) == binary_moment(gsort(x, g))
            cnt += 1
    return cnt


def check_Q_identity_and_footrule(trials=2000):
    cnt = 0
    for _ in range(trials):
        n = random.randint(2, 30)
        x = list(range(n))
        random.shuffle(x)
        Q = sum((v - i) ** 2 for i, v in enumerate(x))
        S = 0
        for tau in range(1, n):
            S += binary_moment([0 if v < tau else 1 for v in x])
        assert Q == 2 * S
        for g in range(1, n):
            # moves of insertion g-sort == chain inversions
            moves = 0
            for r in range(g):
                ch = x[r::g]
                moves += sum(1 for a in range(len(ch)) for b in range(a + 1, len(ch)) if ch[a] > ch[b])
            foot = sum(abs(v - i) for i, v in enumerate(x))
            assert g * moves <= 2 * foot
            # 0-1 principle: projection commutes with g-sort
            y = gsort(x, g)
            for tau in (1, n // 2, n - 1):
                assert gsort([0 if v < tau else 1 for v in x], g) == [0 if v < tau else 1 for v in y]
            cnt += 1
    return cnt


def odd_band(h):
    return [g for g in range(h, 2 * h) if g % 2 == 1]


def check_lemma_C_drift(trials=150):
    """Lemma C (=517.9): E_{g in G_h} M(S_g x) <= (1-delta)M + delta*floor(C^2/4)."""
    cnt = 0
    worst_ratio = 0.0
    for _ in range(trials):
        h = random.randint(16, 60)
        n = random.randint(2 * h, 8 * h)
        p = random.random()
        x = [1 if random.random() < p else 0 for _ in range(n)]
        if random.random() < 0.5:
            x.sort(reverse=True)  # worst-like: all ones first
            k = random.randint(0, n)
            x = x[:k] + sorted(x[k:])
        M = binary_moment(x)
        G = odd_band(h)
        EM = Fraction(sum(binary_moment(gsort(x, g)) for g in G), len(G))
        t = math.ceil(math.log2(2 * h))
        delta = Fraction(1, 3 * (t + 2))
        C = 2 * (t + 25) * h
        assert EM <= (1 - delta) * M + delta * (C * C // 4)
        if M > 0:
            worst_ratio = max(worst_ratio, float(EM) / M)
        cnt += 1
    return cnt, worst_ratio


def check_restricted_sieve(trials=60):
    """Lemma D: sum_theta |F(theta)|^2 <= 474 [log2(2L) M + L m] (float sanity)."""
    import numpy as np
    worst = 0.0
    for _ in range(trials):
        n = random.randint(50, 3000)
        x = [random.randint(0, 1) for _ in range(n)]
        if random.random() < 0.5:  # sparse far-away deviations
            x = sorted(x)
            for _ in range(random.randint(1, 6)):
                i, j = random.randrange(n), random.randrange(n)
                if i < j and x[i] < x[j]:
                    x[i], x[j] = x[j], x[i]
        tau = x.count(0)
        f = np.array([(1 if v == 0 else 0) - (1 if i < tau else 0) for i, v in enumerate(x)], dtype=float)
        idx = np.arange(n) - tau
        m = int((f > 0).sum())
        M = int((np.abs(idx) * np.abs(f)).sum())
        if m == 0:
            continue
        assert M >= m * m
        R = 2 ** random.randint(0, 5)
        thetas = [a / d for d in range(R, 2 * R) for a in range(1, d) if math.gcd(a, d) == 1]
        L = 4 * R * R
        th = np.array(thetas)
        F = np.exp(2j * np.pi * np.outer(th, idx)) @ f
        lhs = float((np.abs(F) ** 2).sum())
        rhs = 474 * (math.log2(2 * L) * M + L * m)
        assert lhs <= rhs
        worst = max(worst, lhs / rhs)
    return trials, worst


def check_weights():
    """w_h(d) <= 5/d (h>=3) and the low transfer w_h(d) <= (1+10/D) w_T(d) on a scaled model."""
    cnt = 0
    for h in range(3, 400):
        G = odd_band(h)
        for d in range(3, 2 * h, 2):
            w = Fraction(sum(1 for g in G if g % d == 0), len(G))
            assert w <= Fraction(5, d)
            cnt += 1
    # scaled transfer check: D=16, T=D^2
    D, T = 16, 256
    GT = odd_band(T)
    for h in range(T, 4 * T, 7):
        Gh = odd_band(h)
        for d in range(3, D + 1, 2):
            wh = Fraction(sum(1 for g in Gh if g % d == 0), len(Gh))
            wT = Fraction(sum(1 for g in GT if g % d == 0), len(GT))
            assert wh <= (1 + Fraction(10, D)) * wT
            cnt += 1
    return cnt


def check_constants():
    """Exact rational constant checks used in the document (h >= T branch, b = 64)."""
    b = 64
    D = 2 ** b
    eps = Fraction(10, D)
    delta = Fraction(1, 393)
    a_high = Fraction(1185 * (4 * b + 10), 2 ** b)
    assert eps + a_high <= delta / 2
    c = delta / 4
    assert c == Fraction(1, 1572)
    lin = 18966  # 2Tm(1+eps) + 18960hm + 2hm  <= 18966 hm (+tiny, absorbed below)
    lin_c = 2 ** 15
    assert lin + 1 <= lin_c
    # fixed-scale noise: (1+eps)*(t+25)^2/(3(t+2)) at t=129, rounded up to 62 (erratum 2026-10-28)
    assert (1 + eps) * Fraction(154 ** 2, 393) <= 62
    noise = 62 + lin_c ** 2 * 393  # Young: k h sqrt M <= (delta/4) M + (k^2/delta) h^2
    K = 2 ** 39
    assert noise <= K
    # 519 schedule: alpha = 8191/8192, A = 2^64: (1-c) + 2K/A <= alpha^2
    alpha = Fraction(8191, 8192)
    A = 2 ** 64
    assert (1 - c) + Fraction(2 * K, A) <= alpha ** 2
    # 517 noise for t in [5,129]: delta_t * (t+25)^2 <= 61
    for t in range(5, 130):
        assert Fraction((t + 25) ** 2, 3 * (t + 2)) <= 61
    # erratum 2026-10-28: the bound is NOT uniform in t (t=132 gives 24649/402 > 61)
    assert Fraction((132 + 25) ** 2, 3 * (132 + 2)) > 61
    return True


def chain_inversions(x, g):
    tot = 0
    for r in range(g):
        ch = x[r::g]
        tot += _inv(ch)
    return tot


def _inv(a):
    if len(a) < 2:
        return 0
    mid = len(a) // 2
    left, right = a[:mid], a[mid:]
    c = _inv(left) + _inv(right)
    left.sort()
    right.sort()
    # count pairs left>right via merge
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            i += 1
        else:
            c += len(left) - i
            j += 1
    return c


def simulate_scaled(Ns=(2 ** 10, 2 ** 12, 2 ** 14), H=16, alpha=0.9, reps=3):
    # H must satisfy ceil(alpha*h) < h for h >= H, else the schedule stalls (cf. 519 H=2^14)
    """Illustration only: same schedule shape with small H/alpha; reports TOTAL/(N log2 N)."""
    out = []
    for N in Ns:
        vals = []
        for _ in range(reps):
            x = list(range(N))
            random.shuffle(x)
            h = (N - 1) // 2
            word = []
            while h >= H:
                word.append(random.choice(odd_band(h)))
                h = math.ceil(alpha * h)
            word.append(1)
            total = 0
            for g in word:
                W = chain_inversions(x, g)
                total += 2 * W + 2 * (N - g)
                x = gsort(x, g)
            assert x == sorted(x)
            vals.append(total / (N * math.log2(N)))
        out.append((N, len(word), sum(vals) / len(vals)))
    return out


if __name__ == "__main__":
    print("Lemma A (L_ell monotone) cases:", check_lemma_A_monotone())
    print("Lemma B (moment formula) cases:", check_lemma_B())
    print("Q identity / footrule / 0-1 cases:", check_Q_identity_and_footrule())
    print("Lemma C (517.9 drift) cases, worst E M_g / M:", check_lemma_C_drift())
    print("Lemma D (restricted sieve) trials, worst lhs/rhs:", check_restricted_sieve())
    print("weights cases:", check_weights())
    print("constants:", check_constants())
    print("scaled simulation (N, passes, TOTAL/(N log2 N)):", simulate_scaled())
    print("ALL CHECKS PASSED")
