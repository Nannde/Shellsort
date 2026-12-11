#!/usr/bin/env python3
"""Exact regression for Section 34's two-prime renewal ledger.

This verifies the explicit six-pass local orbit.  It is not a verifier for the
full D_L schedule, whose extra intervening denominators are intentionally not
present in the local model.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from math import lcm


LIMIT = 29
PRIME_P = 17
PRIME_Q = 19
EVENTS = (34, 38, 51, 57, 119, 133)
AMBIENT = lcm(*EVENTS)
INITIAL_GAP = AMBIENT // EVENTS[0]
LAYER_HEX = (
    "d56594ad2d3dea2a71cb5902c25a42c4e4921291fc85a1ece4252cb0733b01515"
    "cdade7672d292869485b48de7ed743c69e"
)


def canonical_layer_heights() -> list[int]:
    layer_bits = bin(int(LAYER_HEX, 16))[2:].zfill(INITIAL_GAP)
    if len(layer_bits) != INITIAL_GAP or layer_bits.count("1") != 191:
        raise AssertionError("the layer witness must contain 399 bits and 191 ones")
    inverse = pow(INITIAL_GAP, -1, PRIME_P)
    return [
        ((16 - residue) * inverse) % PRIME_P + PRIME_P * int(bit)
        for residue, bit in enumerate(layer_bits)
    ]


def initial_word() -> bytearray:
    heights = canonical_layer_heights()
    runner_length = AMBIENT // INITIAL_GAP
    if min(heights) < 0 or max(heights) >= runner_length:
        raise AssertionError("the explicit runner heights missed the finite cutoff")
    word = bytearray([1]) * AMBIENT
    for residue, height in enumerate(heights):
        for level in range(height):
            word[residue + level * INITIAL_GAP] = 0
    return word


def gap_sort(word: bytearray, gap: int) -> tuple[bytearray, int, int]:
    output = bytearray(len(word))
    changed = 0
    moves = 0
    for residue in range(gap):
        positions = range(residue, len(word), gap)
        zero_count = 0
        ones_seen = 0
        for position in positions:
            if word[position]:
                ones_seen += 1
            else:
                zero_count += 1
                moves += ones_seen
        for level, position in enumerate(range(residue, len(word), gap)):
            value = int(level >= zero_count)
            output[position] = value
            changed += value != word[position]
    return output, changed, moves


def endpoint_histogram(word: bytearray, prime: int, gap: int) -> Counter[int]:
    result: Counter[int] = Counter()
    for residue in range(gap):
        height = 0
        for position in range(residue, len(word), gap):
            if word[position]:
                break
            height += 1
        result[(residue + gap * height) % prime] += 1
    return result


def rectangle_energy(word: bytearray, prime: int, gap: int) -> Fraction:
    zero_counts = [0] * prime
    total_zeros = 0
    for position, value in enumerate(word):
        if not value:
            zero_counts[position % prime] += 1
            total_zeros += 1
    numerator = sum(
        (prime * count - total_zeros) ** 2 for count in zero_counts
    )
    return Fraction(numerator, prime**3 * gap**2)


def atom_energy(word: bytearray, prime: int) -> Fraction:
    zero_counts = [0] * prime
    total_zeros = 0
    for position, value in enumerate(word):
        if not value:
            zero_counts[position % prime] += 1
            total_zeros += 1
    numerator = sum(
        (prime * count - total_zeros) ** 2 for count in zero_counts
    )
    return Fraction(numerator, prime * AMBIENT)


def main() -> None:
    expected_rows = (
        (34, PRIME_P, Fraction(1276808, 15336363), 1, 0),
        (38, PRIME_Q, Fraction(1273786, 15336363), 1, 2244),
        (51, PRIME_P, Fraction(212679, 10224242), 2, 1596),
        (57, PRIME_Q, Fraction(106334, 5112121), 2, 1428),
        (119, PRIME_P, Fraction(724, 312987), 6, 532),
        (133, PRIME_Q, Fraction(4333, 1877922), 6, 544),
    )
    expected_births = {
        (PRIME_P, 38): Fraction(638404, 2261),
        (PRIME_Q, 51): Fraction(636893, 2261),
        (PRIME_P, 57): Fraction(70893, 2261),
        (PRIME_Q, 119): Fraction(212668, 6783),
    }
    expected_moves = (0, 10166, 6384, 7140, 1824, 2040)

    word = initial_word()
    full_cover_energies: dict[int, Fraction] = {}
    for row_index, (
        denominator,
        prime,
        expected_energy,
        expected_support,
        expected_changed,
    ) in enumerate(expected_rows):
        gap = AMBIENT // denominator
        word, changed, moves = gap_sort(word, gap)
        energy = rectangle_energy(word, prime, gap)
        support = len(endpoint_histogram(word, prime, gap))
        if (energy, support, changed, moves) != (
            expected_energy,
            expected_support,
            expected_changed,
            expected_moves[row_index],
        ):
            raise AssertionError(
                (denominator, energy, support, changed, moves, expected_rows)
            )
        full_cover_energies[denominator] = energy
        for target in (PRIME_P, PRIME_Q):
            key = (target, denominator)
            if key in expected_births:
                energy_at_birth = atom_energy(word, target)
                if energy_at_birth != expected_births[key]:
                    raise AssertionError((key, energy_at_birth, expected_births[key]))

    episode_data = (
        (34, PRIME_P, 38, 51),
        (38, PRIME_Q, 51, 57),
        (51, PRIME_P, 57, 119),
        (57, PRIME_Q, 119, 133),
    )
    expected_occupations = (
        Fraction(4149626, 444754527),
        Fraction(636893, 148251509),
        Fraction(732561, 148251509),
        Fraction(212668, 190609083),
    )
    occupations = []
    for previous_cover, prime, birth, death in episode_data:
        eta = Fraction(
            (death - birth) * prime * prime,
            LIMIT * previous_cover * previous_cover,
        )
        occupations.append(eta * full_cover_energies[previous_cover])
    if tuple(occupations) != expected_occupations:
        raise AssertionError((occupations, expected_occupations))
    total = sum(occupations, Fraction(0))
    if total != Fraction(26262640, 1334263581):
        raise AssertionError(total)

    print(
        {
            "ambient": AMBIENT,
            "events": EVENTS,
            "layer_ones": bin(int(LAYER_HEX, 16)).count("1"),
            "full_cover_rows": expected_rows,
            "stable_partition_moves": expected_moves,
            "normalized_occupation": total,
        }
    )


if __name__ == "__main__":
    main()
