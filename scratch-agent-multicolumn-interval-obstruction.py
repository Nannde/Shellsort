from pathlib import Path
from fractions import Fraction
import hashlib
import json
import random

ROOT = Path(__file__).resolve().parent


def inv(x):
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i + 1, len(x)))


def insert(x, q):
    y = list(x)
    moves = comps = 0
    for i in range(q, len(y)):
        v, j = y[i], i
        while j >= q:
            comps += 1
            if y[j - q] < v:
                break
            y[j] = y[j - q]
            j -= q
            moves += 1
        y[j] = v
    return y, moves, comps


def main():
    rng = random.Random(202610111)
    phases = finite = interval_edges = histories = passes = lower_checks = 0
    for K in range(2, 21):
        for r in range(1, K):
            stats = []
            M = (K - 2 + r) // r
            for c in range(r):
                f = [(i + c) // r for i in range(K)]
                ms = [f[j] - f[i] for i in range(K) for j in range(i + 1, K)]
                A = sum(ms)
                B = sum(m * (m - 1) // 2 for m in ms)
                assert max(ms) <= M
                stats.append((A, B, c))
                phases += 1
                for L in sorted(set([1, M, 2 * M])):
                    x = [K * t + i - K * f[i] for t in range(L) for i in range(K)]
                    assert len(set(x)) == len(x)
                    exact = sum(sum(L - d for d in range(min(m, L))) for m in ms)
                    assert inv(x) == exact
                    if L >= M:
                        assert exact == L * A - B
                    for q in range(K, K + r + 1):
                        assert all(x[i] < x[i + q] for i in range(len(x) - q))
                        interval_edges += max(0, len(x) - q)
                    finite += 1
            assert Fraction(sum(A for A, _, _ in stats), r) == Fraction(K * (K * K - 1), 6 * r)
            A, B, c = max(stats)
            assert 6 * r * A >= K * (K * K - 1)
            # One fixed phase and one actual input per complete interleaving.
            N = 4 * K * M + rng.randrange(K)
            L = N // K
            f = [(i + c) // r for i in range(K)]
            x = [K * t + i - K * f[i] for t in range(L) for i in range(K)]
            top = max(x)
            x.extend(top + j + 1 for j in range(N - len(x)))
            initial_inv = L * A - B
            assert 24 * r * initial_inv >= N * (K * K - 1)
            lower_checks += 1
            gens = list(range(K, K + r + 1))
            word = gens[:]
            word += [rng.choice(gens) * rng.randrange(1, 4) for _ in range(4)]
            word += [sum(rng.choices(gens, k=rng.randrange(2, 5))) for _ in range(4)]
            word += [rng.choice(gens) * rng.choice(gens) for _ in range(4)]
            rng.shuffle(word)
            y = x
            for q in word:
                z, w, comps = insert(y, q)
                assert z == x and w == 0 and comps >= w
                y = z
                passes += 1
            z, w, comps = insert(y, 1)
            assert z == sorted(x) and w == initial_inv and comps >= w
            passes += 1
            histories += 1
    names = [Path(__file__).name, "scratch-agent-multicolumn-interval-obstruction.md"]
    result = {
        "all_checks_passed": True,
        "phase_cases": phases,
        "finite_affine_inputs": finite,
        "checked_interval_pairs": interval_edges,
        "actual_fixed_source_histories": histories,
        "actual_complete_passes": passes,
        "finite_lower_bound_checks": lower_checks,
        "unrestricted_fixed_word_optimum_resolved": False,
        "cheap_pair_entry_prefix_constructed": False,
        "lean_verified": False,
        "hashes": {n: hashlib.sha256((ROOT / n).read_bytes()).hexdigest() for n in names},
    }
    (ROOT / "scratch-agent-multicolumn-interval-obstruction-audit.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result))


if __name__ == "__main__":
    main()
