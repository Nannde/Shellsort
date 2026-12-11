"""Arithmetic diagnostics for arbitrary connectors after a Hibbard prefix."""

from __future__ import annotations

import argparse


def closure_hibbard(r: int, dimension: int) -> list[bool]:
    generators = []
    gap = r
    while gap < dimension:
        generators.append(gap)
        gap = 2 * gap + 1
    closure = [False] * dimension
    closure[0] = True
    for value in range(dimension):
        if closure[value]:
            for gap in generators:
                if value + gap < dimension:
                    closure[value + gap] = True
    return closure


def verify_rotation(k_through: int) -> dict[str, int]:
    counts = {"moduli": 0, "distances": 0, "good_shifts": 0}
    for exponent in range(14, k_through + 1):
        r = (1 << exponent) - 1
        n, rows = r // 2048, r // 128
        width = 4 * n + rows + 2
        assert width < rows * 3 // 2
        for distance in range(1, (r + 1) // 2 + 1):
            good = [
                k for k in range(1, rows + 1)
                if n + 1 <= k * distance % r <= r - (3 * n + rows + 1)
            ]
            assert len(good) >= rows // 8, (r, distance, len(good))
            if distance >= 2:
                offset = (width + distance - 1) // distance
                rotation = offset * distance
                assert width <= rotation <= r - width
                assert offset <= 3 * rows // 4
                bad = {k for k in range(1, rows + 1) if k not in good}
                assert all(k + offset not in bad for k in bad if k + offset <= rows)
            counts["distances"] += 1
            counts["good_shifts"] += len(good)
        counts["moduli"] += 1
    return counts


def verify_small_green(k_through: int) -> list[dict[str, int | float]]:
    summaries = []
    for exponent in range(4, k_through + 1):
        r = (1 << exponent) - 1
        dimension = r * r
        closure = closure_hibbard(r, dimension)
        minimum = None
        minimum_q = None
        for q in range((r - 1) // 2, r):
            counts = [0] * q
            green = 0
            for value, covered in enumerate(closure):
                residue = value % q
                if covered:
                    counts[residue] += 1
                else:
                    green += counts[residue]
            if minimum is None or green < minimum:
                minimum, minimum_q = green, q
        summaries.append({"r": r, "B": dimension, "minimum_q": minimum_q, "minimum_green": minimum, "normalized": minimum / (r ** 3)})
    return summaries


def verify_wedge(k_through: int) -> dict[str, int]:
    counts = {"moduli": 0, "semigroup_points": 0, "source_points": 0}
    for exponent in range(6, k_through + 1):
        r = (1 << exponent) - 1
        dimension = r * r // 32
        closure = closure_hibbard(r, dimension)
        for value, covered in enumerate(closure):
            if covered:
                quotient, residue = divmod(value, r)
                assert residue <= quotient
                counts["semigroup_points"] += 1
        source_cutoff = max(1, r // 2048)
        source = {u * r + v * (2 * r + 1) for u in range(source_cutoff + 1) for v in range(source_cutoff + 1)}
        assert len(source) == (source_cutoff + 1) ** 2
        for value in source:
            if value < dimension:
                assert closure[value]
                quotient, residue = divmod(value, r)
                assert quotient <= 3 * source_cutoff and residue <= source_cutoff
                counts["source_points"] += 1
        counts["moduli"] += 1
    return counts


def verify_uniform_source_pairs(exponent: int, distances: tuple[int, ...]) -> dict[str, int]:
    r = (1 << exponent) - 1
    n, rows = r // 2048, r // 128
    dimension = r * r // 64 + 1
    assert dimension < r * r / 32
    source = {u * r + v * (2 * r + 1) for u in range(n + 1) for v in range(n + 1)}
    assert len(source) == (n + 1) ** 2
    counts = {"targets": 0, "source_pairs": 0}
    for distance in distances:
        assert 1 <= distance <= (r + 1) // 2
        q = r - distance
        good = [k for k in range(1, rows + 1) if n + 1 <= k * distance % r <= r - (3 * n + rows + 1)]
        assert len(good) >= rows / 8
        assert len(source) * len(good) * (1 << 33) >= r ** 3
        for s in source:
            for k in good:
                value = s + k * q
                assert 0 < value < dimension
                quotient, residue = divmod(value, r)
                assert residue > quotient
                counts["source_pairs"] += 1
        counts["targets"] += 1
    return counts


def verify_scaled_cutoff() -> dict[str, int]:
    counts = {"cutoffs": 0, "distances": 0, "good_shifts": 0, "branch_checks": 0}
    for exponent, rows in ((14, 64), (14, 127), (15, 64), (15, 255)):
        r = (1 << exponent) - 1
        n, width = rows // 16, rows + 4 * (rows // 16) + 2
        dimension = (rows + 3 * n + 2) * r + n + 1
        array_size = 2 * r * rows
        assert 64 <= rows <= r // 128
        assert dimension <= 2 * rows * r <= array_size
        assert dimension < r * r and 2 * r + 1 < array_size
        assert min(r // 128, array_size // (2 * r)) == rows
        assert (n + 1) ** 2 * 256 >= rows ** 2
        for distance in range(1, (r + 1) // 2 + 1):
            good_count = sum(n < k * distance % r < r - (rows + 3 * n) for k in range(1, rows + 1))
            assert good_count * 8 >= rows
            if distance >= 2:
                offset = (width + distance - 1) // distance
                assert 4 * offset <= 3 * rows
                assert width <= offset * distance <= r - width
            counts["distances"] += 1
            counts["good_shifts"] += good_count
        # Cross-multiplied exact comparison of the proven lower to c times
        # min(D*r,D**3/r**3); no floating point evaluation of the branches.
        assert array_size * rows ** 2 * (1 << 29) * r ** 2 >= 8192 * min(array_size * r ** 4, array_size ** 3)
        counts["branch_checks"] += 1
        counts["cutoffs"] += 1
    return counts


def verify_signed_dyadic_union() -> dict[str, int]:
    counts = {"scales": 0, "prefix_generators": 0, "green_pairs": 0}
    for exponent in (8, 9, 10):
        q = 1 << exponent
        target, dimension = 3 * q - 1, q * q
        generators = set()
        for j in range(1, dimension.bit_length() + 1):
            for gap in ((1 << j) - 1, 3 * (1 << j) - 1, (1 << j) + 1, 1 << j):
                if target < gap < dimension:
                    generators.add(gap)
        assert 4 * q - 1 in generators and 4 * q + 1 in generators
        for gap in generators:
            residue = gap % (2 * q)
            error = -1 if residue == 2 * q - 1 else residue
            coefficient = (gap - error) // (2 * q)
            assert coefficient >= 2 and error in (-1, 0, 1)
        closure = [False] * dimension
        closure[0] = True
        for value in range(dimension):
            if closure[value]:
                for gap in generators:
                    if value + gap < dimension:
                        closure[value + gap] = True
        n = q // 256
        sources = {u * (4 * q - 1) + v * (4 * q + 1) for u in range(n + 1) for v in range(n + 1)}
        assert len(sources) == (n + 1) ** 2
        for s in sources:
            assert closure[s]
            for j in range(8 * n, 16 * n + 1):
                translated = s + 2 * j * target
                assert translated < dimension and not closure[translated]
                counts["green_pairs"] += 1
        assert (n + 1) ** 2 * (8 * n + 1) * (1 << 21) >= q ** 3
        counts["scales"] += 1
        counts["prefix_generators"] += len(generators)
    return counts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rotation-through", type=int, default=14)
    parser.add_argument("--green-through", type=int, default=8)
    parser.add_argument("--wedge-through", type=int, default=10)
    args = parser.parse_args()
    r = (1 << args.rotation_through) - 1
    distances = tuple(sorted({1, 2, 3, r // 2048, r // 128, r // 8, r // 4, (r + 1) // 2}))
    print({
        "rotation": verify_rotation(args.rotation_through),
        "wedge": verify_wedge(args.wedge_through),
        "uniform_source_pairs": verify_uniform_source_pairs(args.rotation_through, distances),
        "scaled_cutoff": verify_scaled_cutoff(),
        "signed_dyadic_union": verify_signed_dyadic_union(),
        "small_green": verify_small_green(args.green_through),
    })


if __name__ == "__main__":
    main()
