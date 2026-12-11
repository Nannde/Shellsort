#!/usr/bin/env python3
"""Exact L=14 synchronized-large-prime prefix regression for Section 41."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm


LIMIT = 14
PRIMES = (11, 13)
ADJACENT_A = 2
COMMON_A = ADJACENT_A * (ADJACENT_A + 1)
AMBIENT = lcm(*range(1, LIMIT + 1))
OLD_COVERS = tuple(prime * ADJACENT_A for prime in PRIMES)
REPAIRS = tuple(prime * (ADJACENT_A + 1) for prime in PRIMES)
TARGETS = tuple(prime * 2 * ADJACENT_A * ADJACENT_A for prime in PRIMES)


def divisors_through(bound: int) -> list[int]:
    return [value for value in range(2, bound + 1) if AMBIENT % value == 0]


def threshold_word() -> bytearray:
    common_gaps = {
        prime: AMBIENT // (prime * COMMON_A) for prime in PRIMES
    }
    word = bytearray(AMBIENT)
    for position in range(AMBIENT):
        signed_height = 0
        for prime in PRIMES:
            gap = common_gaps[prime]
            coordinate = (position % prime) * pow(gap, -1, prime) % prime
            signed_height += gap * (coordinate - (prime - 1) // 2)
        threshold = min(AMBIENT, max(0, AMBIENT // 2 + signed_height))
        word[position] = int(position >= threshold)
    return word


def gap_sort(word: bytearray, denominator: int) -> tuple[bytearray, int, int]:
    gap = AMBIENT // denominator
    output = bytearray(AMBIENT)
    moves = 0
    changed = 0
    for residue in range(gap):
        zero_count = 0
        ones_seen = 0
        for position in range(residue, AMBIENT, gap):
            if word[position]:
                ones_seen += 1
            else:
                zero_count += 1
                moves += ones_seen
        for level, position in enumerate(range(residue, AMBIENT, gap)):
            value = int(level >= zero_count)
            output[position] = value
            changed += value != word[position]
    return output, moves, changed


def atom_energy(word: bytearray, prime: int) -> Fraction:
    counts = [0] * prime
    zeros = 0
    for position, value in enumerate(word):
        if not value:
            counts[position % prime] += 1
            zeros += 1
    numerator = sum((prime * count - zeros) ** 2 for count in counts)
    return Fraction(numerator, prime * AMBIENT)


def main() -> None:
    # Include every large-prime-absent divisor through the last target, not an
    # arbitrarily sparse backbone.  The only selected-prime-bearing events are
    # the dense p checkpoints, old covers, repairs, and targets.
    absent_backbone = {
        value
        for value in divisors_through(max(TARGETS))
        if all(value % prime for prime in PRIMES)
    }
    schedule = sorted(
        set(range(2, LIMIT + 1))
        | absent_backbone
        | set(OLD_COVERS)
        | set(REPAIRS)
        | set(TARGETS)
    )

    expected_atom_energy = {
        11: Fraction(29807233, 36036),
        13: Fraction(21342421, 25740),
    }
    word = threshold_word()
    initial = bytes(word)
    ledger: list[tuple[int, int, int]] = []
    first_change = None
    repair_moves = 0
    repair_output_energy: dict[int, Fraction] = {}

    for denominator in schedule:
        word, moves, changed = gap_sort(word, denominator)
        ledger.append((denominator, moves, changed))
        if first_change is None and moves:
            first_change = denominator
        if denominator in REPAIRS:
            repair_moves += moves
            prime = denominator // (ADJACENT_A + 1)
            repair_output_energy[prime] = atom_energy(word, prime)
        if denominator < TARGETS[0] and bytes(word) != initial:
            raise AssertionError(("the synchronized prefix changed too early", denominator))

    if first_change != 88:
        raise AssertionError(("unexpected first destructive denominator", first_change))
    if repair_moves != 0:
        raise AssertionError("all synchronized adjacent repairs must be no-ops")
    if repair_output_energy != expected_atom_energy:
        raise AssertionError((repair_output_energy, expected_atom_energy))
    target_ledger = [row for row in ledger if row[0] in TARGETS]
    if target_ledger != [(88, 34125, 13650), (104, 40425, 16170)]:
        raise AssertionError(("target ledger changed", target_ledger))

    normalized = sum(
        Fraction((ADJACENT_A + 1) ** 2, AMBIENT) * energy
        for energy in repair_output_energy.values()
    )
    if normalized != Fraction(12434713, 300600300):
        raise AssertionError(normalized)

    # Each full selected-prime cover kills its old D/p packet.  The first
    # following absent checkpoint births a new packet, preserved to the next
    # full cover.  Every birth below occurs while the word is still unchanged.
    episodes = (
        (11, 22, 24, 33),
        (11, 33, 35, 88),
        (13, 26, 28, 39),
        (13, 39, 40, 104),
    )
    occupation = sum(
        (death - birth) * expected_atom_energy[prime]
        for prime, _cover, birth, death in episodes
    )
    normalized_occupation = occupation / (AMBIENT * LIMIT)
    if normalized_occupation != Fraction(4089002651, 181803061440):
        raise AssertionError(normalized_occupation)

    print(
        {
            "limit": LIMIT,
            "ambient": AMBIENT,
            "selected_primes": PRIMES,
            "schedule": schedule,
            "repair_moves": repair_moves,
            "post_repair_normalized_energy": normalized,
            "episodes": episodes,
            "normalized_episode_occupation": normalized_occupation,
            "first_destructive_denominator": first_change,
            "target_ledger": target_ledger,
        }
    )


if __name__ == "__main__":
    main()
