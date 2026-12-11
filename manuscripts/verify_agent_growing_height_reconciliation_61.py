"""Standard-library verifier for the sparse growing-height reconciliation."""

from fractions import Fraction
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


def construct(h, k):
    length = 2 * k
    n = length * h
    scored = []
    for c in range(h):
        for ell in range(length):
            a = k - 1 - ell // 2
            e = ell % 2
            token = c + (a + e * k) * h
            scored.append((2 * (ell - c) + e, token, c, ell))
    scored.sort()
    values = [-1] * n
    distance = 0
    max_distance = 0
    for rank, (_, token, c, ell) in enumerate(scored):
        values[token] = rank
        change = abs(rank - (length * (h - 1 - c) + ell))
        distance += change
        max_distance = max(max_distance, change)
    assert sorted(values) == list(range(n))
    for gap in (k * h + 1, k * h):
        assert all(values[i] < values[i + gap] for i in range(n - gap))
        output, moves = insertion(values, gap)
        assert moves == 0 and output == values
    output, reward = insertion(values, h)
    expected_reward = 3 * h * k * (k - 1) // 2
    assert reward == expected_reward
    footrule = sum(abs(rank - position) for position, rank in enumerate(output))
    rank_shift_bound = length * min(h - 1, length - 1)
    assert max_distance <= rank_shift_bound
    assert distance <= length * h * rank_shift_bound
    block_footrule = sum(abs((h - 1) * (length - ell) - (length + 1) * c)
                         for ell in range(length) for c in range(h))
    coeff = Fraction(length * (2 * length + 1), 6)
    block_lower = (coeff * h * h - Fraction(length * (length - 1) * h, 6)
                   - Fraction(length * (length + 2), 6))
    assert block_footrule >= block_lower
    assert footrule >= block_footrule - distance
    simultaneous_lower = block_lower - length * h * rank_shift_bound
    assert simultaneous_lower <= footrule <= coeff * h * h
    return reward, footrule, distance


def envelope(length, h, t):
    j, r = divmod(t, h)
    return Fraction(2, length) * ((length - j) * t
                                 - max(0, t - length * (h - r)))


def verify_integral(length, h):
    knots = sorted(set([Fraction(j * h) for j in range(length + 1)]
                       + [Fraction(length * (j + 1) * h, length + 1)
                          for j in range(length)]))
    def function(t):
        j = int(t // h)
        return Fraction(2, length) * ((length - j) * t
                                     - max(0, (length + 1) * t
                                           - length * (j + 1) * h))
    integral = sum((right - left) * (function(left) + function(right)) / 2
                   for left, right in zip(knots, knots[1:]))
    expected = Fraction(length * (2 * length + 1) * h * h, 6)
    assert integral == expected
    sampled = sum(envelope(length, h, t) for t in range(1, length * h))
    assert sampled <= integral


def main():
    constructions = integral_cases = fields = 0
    for h in range(2, 33):
        for k in range(2, 17):
            construct(h, k)
            constructions += 1
    rng = Random(610148)
    for _ in range(100):
        construct(rng.randrange(2, 60), rng.randrange(2, 40))
        constructions += 1
    for h, k in ((100, 100), (1000, 10), (10, 100), (2, 200)):
        construct(h, k)
        constructions += 1
    for length in range(1, 21):
        for h in range(1, 31):
            verify_integral(length, h)
            integral_cases += 1
    for length in range(1, 11):
        for h in range(1, 9):
            for _ in range(100):
                heights = [rng.randrange(length + 1) for _ in range(h)]
                t = sum(heights)
                j, r = divmod(t, h)
                reference = [j + (c < r) for c in range(h)]
                hh = sum(abs(n - a) for n, a in zip(heights, reference))
                assert hh <= envelope(length, h, t)
                fields += 1
    print(f"passed {constructions} actual score constructions, including "
          "growing height and h=1000; all arcs, three pass replays, exact R "
          "and simultaneous F/rank-distance bounds verified")
    print(f"passed {integral_cases} exact rational secant integrals and "
          f"sampled trapezoids, {fields} integer height fields")


if __name__ == "__main__":
    main()
