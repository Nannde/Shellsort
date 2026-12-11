"""Fresh ordinary-history calibration of TC; no frozen imports."""
from math import ceil, log2
from random import Random


def held(x, g):
    return all(x[i] < x[i + g] for i in range(max(0, len(x) - g)))


def footrule(x):
    return sum(abs(i - v) for i, v in enumerate(x))


def complete_pass(x, g):
    n = len(x)
    touched = [0] * n
    moves = 0
    for i in range(g, n):
        j = i
        while j >= g and x[j - g] > x[j]:
            a, b = x[j - g], x[j]
            touched[a] += 1
            touched[b] += 1
            x[j - g], x[j] = b, a
            moves += 1
            j -= g
    return moves, max(touched, default=0)


def run_one(original, roots, requested_d):
    n = len(original)
    top = 1 << max(0, ceil(log2(max(1, n))) - 1)
    # top<=n, 2top>=n, including the exact power-of-two boundary.
    x = list(original)
    direct = list(original)
    g_old = [top + r % top for r in roots]
    stages = lower = boundaries = matching_moves = total = 0
    q = top
    while q:
        d = min(len(roots), max(1, requested_d(q)))
        moves, _ = complete_pass(x, q)
        direct_moves, _ = complete_pass(direct, q)
        assert x == direct and moves == direct_moves
        total += moves
        if q == top:
            gaps = list(g_old[:d])
        else:
            gaps = [q + (pow(3, -1, q) * (g % q) % q if q > 1 else 0)
                    for g in g_old[:d]]
            for g, old in zip(gaps, g_old):
                m, rem = divmod(3 * g - old, q)
                assert rem == 0 and 0 <= m <= 3
                assert held(x, old) and held(x, q) and held(x, 3 * g)
        m = 1 << ceil(log2(d))
        for g in gaps:
            entry = list(x)
            expected = list(x)
            direct_call, _ = complete_pass(expected, g)
            actual_call = 0
            multiplier = m
            while multiplier:
                c = multiplier * g
                f0 = footrule(x)
                if multiplier < m:
                    assert held(x, 2 * c) and held(x, 3 * c)
                moves, max_participation = complete_pass(x, c)
                assert footrule(x) <= f0
                if multiplier == m:
                    assert moves * c <= 2 * f0
                    boundaries += 1
                else:
                    assert max_participation <= 1
                    matching_moves += moves
                    lower += 1
                actual_call += moves
                multiplier //= 2
            assert x == expected and actual_call <= direct_call
            direct_expected, _ = complete_pass(direct, g)
            assert direct == expected and direct_expected == direct_call
            assert all(held(x, prior) for prior in gaps[:gaps.index(g) + 1])
            total += actual_call
        g_old = gaps
        q //= 2
        stages += 1
    assert x == list(range(n)) and direct == x
    return stages, lower, boundaries, matching_moves, total


if __name__ == '__main__':
    rng = Random(1919026)
    counts = [0] * 5
    histories = 0
    for n in list(range(2, 96)) + [127, 128, 129, 255, 256, 257]:
        for trial in range(16):
            roots = [rng.randrange(1 << 12) for _ in range(18)]
            x = list(range(n))
            if trial == 0:
                x.reverse()
            elif trial == 1:
                x = x[n // 2:] + x[:n // 2]
            else:
                rng.shuffle(x)
            got = run_one(x, roots, lambda q: 1 + int(log2(q + 1)))
            counts = [a + b for a, b in zip(counts, got)]
            histories += 1
    print(dict(zip(('stages', 'lower_matching_passes', 'boundary_passes',
                    'matching_moves', 'all_moves'), counts)),
          {'ordinary_histories': histories, 'terminal': 0})
