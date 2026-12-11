from pathlib import Path
from fractions import Fraction
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def inv(x):
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i + 1, len(x)))


def insertion(x, q):
    y = list(x)
    moves = comparisons = 0
    for i in range(q, len(y)):
        val, j = y[i], i
        while j >= q:
            comparisons += 1
            if y[j - q] < val:
                break
            y[j] = y[j - q]
            j -= q
            moves += 1
        y[j] = val
    return y, moves, comparisons


def source(K, r, L, c):
    return [K * t + i - K * ((i + c) // r) for t in range(L) for i in range(K)]


def main():
    repair_inputs = escape_cases = genus_cases = 0
    for m in range(2, 8):
        for r in range(2, 8):
            K = m * r
            for L in sorted(set([1, m - 1, 2 * m])):
                N = K * L
                z = [m * t - (m - 1) * a for t in range(L) for a in range(m)]
                v = sorted(z)
                D = m * L + sum((m - h) * max(0, L - h) + h * max(0, L - m + 1 + h)
                                for h in range(1, m))
                assert D == sum(v[j2] - v[j1] < m for j1 in range(len(v))
                                for j2 in range(j1, len(v)))
                if L >= m - 1:
                    assert D == m * m * L - m * (m - 1) * (2 * m - 1) // 6
                total_moves = total_residual = 0
                for c in range(r):
                    x = source(K, r, L, c)
                    expected = [r * v[j] + b - K * (b >= r - c)
                                for j in range(m * L) for b in range(r)]
                    y, wr, cr = insertion(x, r)
                    assert y == expected
                    assert wr == r * inv(z)
                    if L >= m - 1:
                        assert Fraction(wr) == Fraction(N * (m * m - 1), 6) - Fraction(K * (m * m - 1) * (m - 2), 24)
                    residual = inv(y)
                    assert residual == c * (r - c) * D
                    final, w1, c1 = insertion(y, 1)
                    assert final == sorted(x) and w1 == residual
                    assert cr + c1 <= wr + w1 + 2 * N
                    if L >= 2 * m:
                        assert 12 * inv(x) >= N * r * (m * m - 1)
                        assert Fraction(wr + w1) <= Fraction(N * (m * m - 1), 6) + Fraction(N * K, 4)
                    total_moves += wr + w1
                    total_residual += residual
                    repair_inputs += 1
                assert Fraction(total_residual, r) == Fraction((r * r - 1) * D, 6)
                if L >= m - 1:
                    assert Fraction(total_moves, r) <= Fraction(N * (m * m - 1), 6) + Fraction(N * K * (r * r - 1), 6 * r * r)
    for K in range(2, 12):
        for r in range(1, K):
            conductor = K * ((K - 2 + r) // r)
            holes = {a * K + b for b in range(1, K) for a in range((b + r - 1) // r)}
            reachable = [False] * (conductor + K + r + 1)
            reachable[0] = True
            for n in range(1, len(reachable)):
                reachable[n] = any(n >= g and reachable[n - g] for g in range(K, K + r + 1))
            assert holes == {n for n in range(1, len(reachable)) if not reachable[n]}
            u, v = divmod(K - 1, r)
            assert len(holes) == r * u * (u + 1) // 2 + (u + 1) * v
            assert max(holes) + 1 == conductor
            genus_cases += 1
            L = 3
            for q in range(1, min(conductor + 2, 22)):
                actual = sum(insertion(source(K, r, L, c), q)[1] for c in range(r))
                formula = 0
                for n in range(1, (K * L - 1) // q + 1):
                    t, s = divmod(n * q, K)
                    formula += max(0, L - t) * (K - s) * min(r, max(0, s - r * t))
                assert actual == formula
                escape_cases += 1
    names = [Path(__file__).name, "scratch-agent-multicolumn-outside-repair.md"]
    result = {
        "all_checks_passed": True,
        "actual_two_pass_source_histories": repair_inputs,
        "exact_first_escape_average_cases": escape_cases,
        "interval_semigroup_cases": genus_cases,
        "uniform_all_input_merger_upper_claimed": False,
        "unrestricted_shellsort_resolved": False,
        "hashes": {n: hashlib.sha256((ROOT / n).read_bytes()).hexdigest() for n in names},
    }
    (ROOT / "scratch-agent-multicolumn-outside-repair-audit.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
