"""Exact checks of the growing actual partial-pair joint budget."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from random import Random


def insertion(values, gap):
    values = list(values)
    moves = 0
    for i in range(gap, len(values)):
        key = values[i]
        j = i
        while j >= gap and values[j - gap] > key:
            values[j] = values[j - gap]
            j -= gap
            moves += 1
        values[j] = key
    return values, moves


@lru_cache(None)
def terminal_max(k):
    """Polynomial isotonic corridor DP for the actual post fixed image."""
    m = 2 * k
    previous = [0] * (m + 1)
    for i in range(m):
        lower, upper = max(0, i - k), min(m, i + k)
        current = [-10**9] * (m + 1)
        best = -10**9
        for x in range(m + 1):
            best = max(best, previous[x])
            if lower <= x <= upper:
                current[x] = best + abs(x - i)
        previous = current
    return max(previous)


def random_extension(k, rng):
    n = 2 * k
    available = list(range(n))
    remaining = [1 + (r > 0) for r in range(n)]
    word = []
    while available:
        index = rng.randrange(len(available))
        token = available.pop(index)
        word.append(token)
        if token < n:
            for r in (token, token + 1):
                if r < n:
                    remaining[r] -= 1
                    if remaining[r] == 0:
                        available.append(r + n)
    assert len(word) == 2 * n
    return word


def values_from_word(word):
    values = [0] * len(word)
    for rank, token in enumerate(word):
        values[token] = rank
    return values


def check_assignment(k, values):
    n = 2 * k
    for gap in (n + 1, n):
        assert all(values[r] < values[r + gap] for r in range(2 * n - gap))
        output, moves = insertion(values, gap)
        assert moves == 0 and output == list(values)
    output, reward = insertion(values, 2)
    rmax = 3 * k * (k - 1)
    deficiency = rmax - reward
    assert deficiency >= 0
    footrule = sum(abs(v - i) for i, v in enumerate(output))
    assert footrule % 2 == 0
    terminal = footrule // 2
    word = sorted(range(2 * n), key=values.__getitem__)
    eta = [0] * n
    partial = [0, 0]
    counts = [0, 0]
    hamming_sum = 0
    for threshold, token in enumerate(word, 1):
        r = token % n
        parity = r % 2
        assert eta[r] == (0 if token < n else 1)
        partial[parity] += 1 if eta[r] == 0 else -1
        eta[r] += 1
        counts[parity] += 1
        assert all(eta[r] != 2 or eta[r - 1] >= 1 for r in range(1, n))
        pe, po = partial
        p = pe + po
        delta = counts[0] - counts[1]
        assert -p <= delta <= p + 2
        assert p % 2 == threshold % 2
        hamming = abs(delta - threshold % 2)
        assert hamming <= p + 2
        if p % 2:
            assert hamming <= p + 1
        assert deficiency >= pe * (pe - 1) // 2 + po * (po - 1) // 2
        assert (p - 1)**2 <= 4 * deficiency + 1
        hamming_sum += hamming
    assert hamming_sum == footrule
    assert max(0, terminal - 6 * k)**2 <= 4 * k * k * (4 * deficiency + 1)
    smax = terminal_max(k)
    assert terminal <= smax and smax >= k * (k + 1)
    if k >= 32:
        if 64 * deficiency < k * k:
            assert 4 * terminal <= 3 * k * k
        for alpha in (Fraction(1, 100), Fraction(1), Fraction(4)):
            gap = deficiency + alpha * (smax - terminal)
            assert gap >= min(Fraction(1, 64), alpha / 4) * k * k
    return reward, terminal


def verify_local_overlap():
    orders = overlaps = 0
    for apos in combinations(range(4), 2):
        aa = iter((0, 2))
        bb = iter((1, 3))
        word = [next(aa) if i in apos else next(bb) for i in range(4)]
        inversions = sum(word[i] > word[j] for i in range(4) for j in range(i + 1, 4))
        assert inversions <= 3
        if set(word[:2]) == {0, 1}:
            assert inversions <= 2
            overlaps += 1
        orders += 1
    assert orders == 6 and overlaps == 4


def main():
    verify_local_overlap()
    examples = random_cases = 0
    for k in range(2, 201):
        n = 2 * k
        maximal_word = sorted(range(2 * n),
                              key=lambda token: -2 * (token % n) + 3 * (token // n))
        reward, _ = check_assignment(k, values_from_word(maximal_word))
        assert reward == 3 * k * (k - 1)
        values = [0] * (4 * k)
        for a in range(k):
            values[2 * a] = k + a
            values[2 * a + 1] = a
            values[2 * k + 2 * a] = 3 * k + a
            values[2 * k + 2 * a + 1] = 2 * k + a
        _, terminal = check_assignment(k, values)
        assert terminal == k * (k + 1)
        examples += 2
    rng = Random(610151)
    for k in list(range(2, 65)) + [100, 128, 200]:
        for _ in range(10):
            check_assignment(k, values_from_word(random_extension(k, rng)))
            random_cases += 1
    print("all six local merge orders and four overlap orders verified")
    print(f"passed {examples} explicit actual witnesses (k<=200) and "
          f"{random_cases} random literal-history extensions; all shared "
          "cuts, local deficiency, exact parity Hamming/coarea, and final "
          "quadratic-deficit inequalities verified")
    print("terminal maxima used polynomial corridor DP only; "
          "no growing exponential rank-grid scan")


if __name__ == "__main__":
    main()
