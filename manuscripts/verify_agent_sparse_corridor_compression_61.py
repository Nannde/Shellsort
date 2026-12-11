"""Exact standard-library verifier for boundary-block corridor compression."""

from itertools import combinations_with_replacement
from random import Random

NEG = -10**18


def full_dp(lower, upper, physical):
    b = max(upper, default=0)
    values = [0] * (b + 1)
    for lo, up, p in zip(lower, upper, physical):
        next_values = [NEG] * (b + 1)
        best = NEG
        for x in range(b + 1):
            best = max(best, values[x])
            if lo <= x <= up:
                next_values[x] = best + abs(x - p)
        values = next_values
    return max(values)


def blocks_of(lower, upper):
    blocks = []
    start = 0
    for stop in range(1, len(lower) + 1):
        if stop == len(lower) or (lower[stop], upper[stop]) != (
                lower[start], upper[start]):
            blocks.append((start, stop, lower[start], upper[start]))
            start = stop
    return blocks


def natural_weight(start, stop, level):
    n = stop - start
    k = max(0, min(n, level - start))
    return n * (start + stop - 1) // 2 - n * level + 2 * k * (
        level - start) - k * (k - 1)


def tri_positive(z):
    z = max(z, 0)
    return z * (z + 1) // 2


def clipped_weight(start, stop, level, offset, b):
    affine = natural_weight(start + offset, stop + offset, level)
    low_correction = (tri_positive(-offset - start)
                      - tri_positive(-offset - stop))
    high_correction = (tri_positive(offset + stop - 1 - b)
                       - tri_positive(offset + start - 1 - b))
    return affine - low_correction - high_correction


def compressed_dp(lower, upper, physical, check_flatten=True):
    if not lower:
        return 0
    blocks = blocks_of(lower, upper)
    levels = sorted(set(lower) | set(upper))
    previous = [0] * len(levels)
    for start, stop, lo, up in blocks:
        current = [NEG] * len(levels)
        best = NEG
        for k, value in enumerate(levels):
            best = max(best, previous[k])
            if lo <= value <= up:
                weight = sum(abs(value - p) for p in physical[start:stop])
                current[k] = best + weight
        previous = current
    return max(previous)


def check_case(lower, upper, physical):
    assert all(l <= u for l, u in zip(lower, upper))
    assert list(lower) == sorted(lower) and list(upper) == sorted(upper)
    assert list(physical) == sorted(physical)
    full = full_dp(lower, upper, physical)
    compressed = compressed_dp(lower, upper, physical)
    assert full == compressed, (lower, upper, physical, full, compressed)


def check_flatten(lower, upper, physical, vector):
    assert list(vector) == sorted(vector)
    assert all(l <= x <= u for l, x, u in zip(lower, vector, upper))
    b = max(upper)
    vector = list(vector)
    before = sum(abs(x - p) for x, p in zip(vector, physical))
    for start, stop, lo, up in blocks_of(lower, upper):
        lo = max(lo, vector[start - 1] if start else 0)
        up = min(up, vector[stop] if stop < len(vector) else b)
        old = sum(abs(vector[i] - physical[i]) for i in range(start, stop))
        left = sum(abs(lo - physical[i]) for i in range(start, stop))
        right = sum(abs(up - physical[i]) for i in range(start, stop))
        assert max(left, right) >= old
        vector[start:stop] = [lo if left >= right else up] * (stop - start)
    assert vector == sorted(vector)
    assert all(l <= x <= u for l, x, u in zip(lower, vector, upper))
    assert sum(abs(x - p) for x, p in zip(vector, physical)) >= before
    for start, stop, _, _ in blocks_of(lower, upper):
        assert len(set(vector[start:stop])) == 1


def main():
    exhaustive = random_cases = weights = flatten_cases = 0
    for m in range(1, 6):
        caps = list(combinations_with_replacement(range(m + 1), m))
        for lower in caps:
            for upper in caps:
                if all(l <= u for l, u in zip(lower, upper)):
                    check_case(lower, upper, range(m))
                    exhaustive += 1
    rng = Random(610142)
    for a, b in ((4, 4), (8, 8), (10, 11), (25, 30), (100, 100)):
        for _ in range(1000):
            lower = sorted(rng.randrange(b + 1) for _ in range(a))
            second = sorted(rng.randrange(b + 1) for _ in range(a))
            upper = [max(l, u) for l, u in zip(lower, second)]
            physical = sorted(rng.randrange(b + 1) for _ in range(a))
            check_case(lower, upper, physical)
            random_cases += 1
            # Generate a feasible vector using a monotone clamp.
            vector = sorted(rng.randrange(b + 1) for _ in range(a))
            vector = [max(l, min(u, x)) for l, u, x in zip(
                lower, upper, vector)]
            check_flatten(lower, upper, physical, vector)
            flatten_cases += 1
    for start in range(-5, 6):
        for stop in range(start + 1, start + 9):
            for level in range(-7, 14):
                assert natural_weight(start, stop, level) == sum(
                    abs(level - i) for i in range(start, stop))
                weights += 1
    tail_cases = 0
    for a, b in ((5, 5), (6, 5), (12, 12)):
        for aa in range(a + 1):
            for bb in range(b + 1):
                remaining_a, remaining_b = a - aa, b - bb
                if not remaining_a:
                    continue
                physical = [max(0, min(remaining_b, aa + u - bb))
                            for u in range(remaining_a)]
                for start in range(remaining_a):
                    for stop in range(start + 1, remaining_a + 1):
                        for level in range(remaining_b + 1):
                            assert clipped_weight(start, stop, level, aa - bb,
                                                  remaining_b) == sum(
                                abs(level - p) for p in physical[start:stop])
                            weights += 1
                lower = sorted(rng.randrange(remaining_b + 1)
                               for _ in range(remaining_a))
                other = sorted(rng.randrange(remaining_b + 1)
                               for _ in range(remaining_a))
                upper = [max(l, u) for l, u in zip(lower, other)]
                check_case(lower, upper, physical)
                tail_cases += 1
    check_case((0, 1, 1, 1, 1), (2, 2, 2, 2, 2), range(5))
    assert compressed_dp((0, 1, 1, 1, 1), (2, 2, 2, 2, 2), range(5)) == 7
    check_case((0, 1, 1, 4), (1, 1, 2, 4), range(4))
    assert compressed_dp((0, 1, 1, 4), (1, 1, 2, 4), range(4)) == 3
    print(f"passed {exhaustive} exhaustive corridors (m<=5), "
          f"{random_cases} random arbitrary physical cases, "
          f"{flatten_cases} constructive flattenings")
    print(f"passed {tail_cases} natural tail corridors, {weights} exact "
          "triangular weights, local-bound and actual-D8 examples")


if __name__ == "__main__":
    main()
