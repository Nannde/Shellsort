#!/usr/bin/env python3
"""Exact literal ledger for the repaired target-prime chain 2,3,8,9,128.

The ambient length is D = p * lcm(2,3,8,9,128) * scale = 1152*p*scale.
The initial word is the center-zero canonical p-fan at full-p cofactor 2.
All arithmetic diagnostics use Python integers and fractions.Fraction.

This is a finite theorem-finding ledger.  It does not assert an asymptotic
upper bound for the full repaired Shellsort schedule.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt


COFACTORS = (2, 3, 8, 9, 128)
BASE_MULTIPLIER = 1152
REPAIR_COFACTORS = frozenset((3, 9))


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    limit = isqrt(n)
    divisor = 3
    while divisor <= limit:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def canonical_word(
    length: int, prime: int, gap: int, center: int = 0, base_height: int = 0
) -> bytearray:
    """Return the canonical fan with heights M+[(center-r)gap^-1]_p."""
    if length % gap:
        raise ValueError("gap must divide the ambient length")
    if gcd(gap, prime) != 1:
        raise ValueError("canonical gap must be invertible modulo the target prime")
    inverse = pow(gap, -1, prime)
    word = bytearray([1]) * length
    chain_length = length // gap
    for residue in range(gap):
        zero_height = base_height + ((center - residue) * inverse) % prime
        if zero_height > chain_length:
            raise ValueError("canonical zero height exceeds the finite chain")
        for level in range(zero_height):
            word[residue + level * gap] = 0
    return word


def gap_sort_in_place(word: bytearray, gap: int) -> int:
    """Stable-sort all binary gap chains and return their exact move count."""
    length = len(word)
    moves = 0
    for residue in range(gap):
        zero_count = 0
        ones_seen = 0
        for position in range(residue, length, gap):
            if word[position]:
                ones_seen += 1
            else:
                zero_count += 1
                moves += ones_seen
        for level, position in enumerate(range(residue, length, gap)):
            word[position] = 0 if level < zero_count else 1
    return moves


def gap_inversions(word: bytearray, gap: int) -> int:
    """Return the moves a gap sort would perform, without mutating the word."""
    moves = 0
    for residue in range(gap):
        ones_seen = 0
        for position in range(residue, len(word), gap):
            if word[position]:
                ones_seen += 1
            else:
                moves += ones_seen
    return moves


def hamming_distance(left: bytearray, right: bytearray) -> int:
    return sum(a != b for a, b in zip(left, right))


def numerical_semigroup_gaps(first: int, second: int) -> list[int]:
    """Gaps of <first,second>; intended only for the small compressed ledger."""
    if gcd(first, second) != 1:
        raise ValueError("semigroup generators must be coprime")
    frobenius = first * second - first - second
    representable = [False] * (frobenius + 1)
    for left in range(frobenius // first + 1):
        for right in range((frobenius - left * first) // second + 1):
            representable[left * first + right * second] = True
    return [value for value, present in enumerate(representable) if not present]


def endpoint_histogram(word: bytearray, prime: int, gap: int) -> Counter[int]:
    histogram: Counter[int] = Counter()
    length = len(word)
    for residue in range(gap):
        zero_height = 0
        for position in range(residue, length, gap):
            if word[position]:
                break
            zero_height += 1
        endpoint = (residue + zero_height * gap) % prime
        histogram[endpoint] += 1
    return histogram


def prime_rectangle_energy(word: bytearray, prime: int, gap: int) -> Fraction:
    """Return R_p = (p*h^2)^(-1) sum_c (Z_c-w/p)^2 exactly."""
    zero_counts = [0] * prime
    total_zeros = 0
    for position, bit in enumerate(word):
        if not bit:
            zero_counts[position % prime] += 1
            total_zeros += 1
    numerator = sum((prime * count - total_zeros) ** 2 for count in zero_counts)
    return Fraction(numerator, prime**3 * gap**2)


def zero_histogram(word: bytearray, prime: int) -> list[int]:
    counts = [0] * prime
    for position, bit in enumerate(word):
        if not bit:
            counts[position % prime] += 1
    return counts


def energy_from_zero_histogram(counts: list[int], prime: int, gap: int) -> Fraction:
    total_zeros = sum(counts)
    numerator = sum((prime * count - total_zeros) ** 2 for count in counts)
    return Fraction(numerator, prime**3 * gap**2)


def endpoint_green_energy(
    histogram: Counter[int], prime: int, gap: int
) -> Fraction:
    """Recover R_p from Delta_gap Z = starts-endpoints on the p-cycle."""
    starts = [0] * prime
    for residue in range(gap):
        starts[residue % prime] += 1
    difference = [starts[c] - histogram.get(c, 0) for c in range(prime)]
    heights = [0] * prime
    step = gap % prime
    current = 0
    for _ in range(1, prime):
        following = (current + step) % prime
        heights[following] = heights[current] + difference[following]
        current = following
    if heights[current] + difference[0] != heights[0]:
        raise AssertionError("endpoint divergence does not close around the prime cycle")
    total = sum(heights)
    numerator = sum((prime * height - total) ** 2 for height in heights)
    return Fraction(numerator, prime**3 * gap**2)


def coarse_eta(prime: int, current: int, following: int) -> Fraction:
    """The full-cover coarse efficiency for L=2p-1."""
    limit = 2 * prime - 1
    return Fraction(prime * (following - current), limit * current * current)


def compressed_histogram(histogram: Counter[int]) -> list[dict[str, object]]:
    by_mass: dict[int, list[int]] = {}
    for residue, mass in sorted(histogram.items()):
        by_mass.setdefault(mass, []).append(residue)
    return [
        {"mass": mass, "residues": residues}
        for mass, residues in sorted(by_mass.items(), reverse=True)
    ]


def run_ledger(prime: int, scale: int = 1, center: int = 0) -> dict[str, object]:
    if prime <= 3 or not is_prime(prime):
        raise ValueError("target p must be a prime greater than 3")
    if scale < 1:
        raise ValueError("scale must be positive")
    length = BASE_MULTIPLIER * prime * scale
    initial_gap = length // (prime * COFACTORS[0])
    word = canonical_word(length, prime, initial_gap, center=center)
    rows: list[dict[str, object]] = []
    previous_cofactor: int | None = None
    core_gap = initial_gap
    core_height = 0
    for index, cofactor in enumerate(COFACTORS):
        gap = length // (prime * cofactor)
        moves = gap_sort_in_place(word, gap)
        next_core_gap = gcd(core_gap, gap)
        shear_q = core_gap // next_core_gap
        shear_v = gap // next_core_gap
        semigroup_gaps = numerical_semigroup_gaps(prime, shear_q)
        phase_counts = [0] * shear_v
        for value in semigroup_gaps:
            phase_counts[value % shear_v] += 1
        phase_floor = len(semigroup_gaps) // shear_v
        phase_l1 = sum(abs(count - phase_floor) for count in phase_counts)
        core_height = core_height * shear_q + shear_v * phase_floor
        core_gap = next_core_gap
        core_word = canonical_word(
            length, prime, core_gap, center=center, base_height=core_height
        )
        distance_to_core = hamming_distance(word, core_word)
        histogram = endpoint_histogram(word, prime, gap)
        zero_counts = zero_histogram(word, prime)
        energy = energy_from_zero_histogram(zero_counts, prime, gap)
        endpoint_energy = endpoint_green_energy(histogram, prime, gap)
        if endpoint_energy != energy:
            raise AssertionError(
                f"checkpoint energy mismatch at p={prime}, cofactor={cofactor}: "
                f"{energy} != {endpoint_energy}"
            )
        following = COFACTORS[index + 1] if index + 1 < len(COFACTORS) else None
        eta = coarse_eta(prime, cofactor, following) if following is not None else None
        rows.append(
            {
                "cofactor": cofactor,
                "kind": "repair" if cofactor in REPAIR_COFACTORS else "prescribed",
                "gap": gap,
                "moves": moves,
                "moves_over_D": Fraction(moves, length),
                "endpoint_histogram": dict(sorted(histogram.items())),
                "endpoint_multiplicities": compressed_histogram(histogram),
                "R": energy,
                "R_from_endpoints": endpoint_energy,
                "zero_counts": zero_counts,
                "coarse_eta_to_next": eta,
                "coarse_eta_times_R": eta * energy if eta is not None else None,
                "previous_cofactor": previous_cofactor,
                "core_gap": core_gap,
                "core_height": core_height,
                "core_shear_q": shear_q,
                "core_shear_v": shear_v,
                "semigroup_phase_counts": phase_counts,
                "semigroup_phase_floor": phase_floor,
                "semigroup_phase_l1": phase_l1,
                "distance_to_canonical_core": distance_to_core,
                "cumulative_core_gap_inversions": gap_inversions(word, core_gap),
            }
        )
        previous_cofactor = cofactor
    if rows[0]["moves"] != 0:
        raise AssertionError("the initial canonical cover must be a no-op")
    expected_first_repair = length * (prime * prime - 1) // (36 * prime)
    if rows[1]["moves"] != expected_first_repair:
        raise AssertionError("the 2->3 repair move formula failed")
    if rows[1]["distance_to_canonical_core"] != 0:
        raise AssertionError("the 2->3 cell must compress exactly to its gcd core")
    if rows[2]["distance_to_canonical_core"] != 0:
        raise AssertionError("the following ->8 cell must compress exactly to its gcd core")
    expected_cofactor_8 = 10 * scale * (prime * prime - 1)
    if rows[2]["moves"] != expected_cofactor_8:
        raise AssertionError("the compressed ->8 move formula failed")
    repair_9_shift = 1 if prime % 8 in (1, 7) else 25
    expected_second_repair = 2 * scale * (prime * prime - repair_9_shift) // 3
    if rows[3]["moves"] != expected_second_repair:
        raise AssertionError("the observed mod-8 quasi-polynomial for repair 9 failed")
    for row in rows:
        histogram = row["endpoint_histogram"]
        assert isinstance(histogram, dict)
        if sum(histogram.values()) != row["gap"]:
            raise AssertionError("endpoint multiplicities must sum to the chain count")
    return {
        "prime": prime,
        "L": 2 * prime - 1,
        "scale": scale,
        "D": length,
        "center": center % prime,
        "cofactors": COFACTORS,
        "rows": rows,
    }


def run_compressed_ledger(
    prime: int, scale: int, center: int = 0
) -> dict[str, object]:
    """Aggregate the scale fibers without allocating a word of length 1152*p*scale."""
    if scale < 1 or gcd(scale, prime) != 1:
        raise ValueError("compressed scale must be positive and coprime to p")
    scale_mod = scale % prime
    inverse_scale = pow(scale_mod, -1, prime)
    base_ledgers: list[tuple[int, int, dict[str, object]]] = []
    for physical_residue in range(prime):
        multiplicity = 0
        if physical_residue < scale:
            multiplicity = (scale - 1 - physical_residue) // prime + 1
        if not multiplicity:
            continue
        fiber_center = ((center - physical_residue) * inverse_scale) % prime
        base_ledgers.append(
            (physical_residue, multiplicity, run_ledger(prime, scale=1, center=fiber_center))
        )

    rows: list[dict[str, object]] = []
    for index, cofactor in enumerate(COFACTORS):
        template = base_ledgers[0][2]["rows"][index]  # type: ignore[index]
        assert isinstance(template, dict)
        moves = 0
        endpoints: Counter[int] = Counter()
        zeros = [0] * prime
        distance = 0
        core_inversions = 0
        for physical_residue, multiplicity, ledger in base_ledgers:
            row = ledger["rows"][index]  # type: ignore[index]
            assert isinstance(row, dict)
            moves += multiplicity * int(row["moves"])
            distance += multiplicity * int(row["distance_to_canonical_core"])
            core_inversions += multiplicity * int(row["cumulative_core_gap_inversions"])
            endpoint_map = row["endpoint_histogram"]
            zero_map = row["zero_counts"]
            assert isinstance(endpoint_map, dict) and isinstance(zero_map, list)
            for base_residue, mass in endpoint_map.items():
                target = (physical_residue + scale_mod * int(base_residue)) % prime
                endpoints[target] += multiplicity * int(mass)
            for base_residue, mass in enumerate(zero_map):
                target = (physical_residue + scale_mod * base_residue) % prime
                zeros[target] += multiplicity * int(mass)

        gap = int(template["gap"]) * scale
        energy = energy_from_zero_histogram(zeros, prime, gap)
        endpoint_energy = endpoint_green_energy(endpoints, prime, gap)
        if energy != endpoint_energy:
            raise AssertionError("compressed zero-count and endpoint energies disagree")
        following = COFACTORS[index + 1] if index + 1 < len(COFACTORS) else None
        eta = coarse_eta(prime, cofactor, following) if following is not None else None
        rows.append(
            {
                "cofactor": cofactor,
                "kind": template["kind"],
                "gap": gap,
                "moves": moves,
                "moves_over_D": Fraction(moves, BASE_MULTIPLIER * prime * scale),
                "endpoint_histogram": dict(sorted(endpoints.items())),
                "endpoint_multiplicities": compressed_histogram(endpoints),
                "R": energy,
                "R_from_endpoints": endpoint_energy,
                "zero_counts": zeros,
                "coarse_eta_to_next": eta,
                "coarse_eta_times_R": eta * energy if eta is not None else None,
                "previous_cofactor": template["previous_cofactor"],
                "core_gap": int(template["core_gap"]) * scale,
                "core_height": template["core_height"],
                "core_shear_q": template["core_shear_q"],
                "core_shear_v": template["core_shear_v"],
                "semigroup_phase_counts": template["semigroup_phase_counts"],
                "semigroup_phase_floor": template["semigroup_phase_floor"],
                "semigroup_phase_l1": template["semigroup_phase_l1"],
                "distance_to_canonical_core": distance,
                "cumulative_core_gap_inversions": core_inversions,
            }
        )
    return {
        "prime": prime,
        "L": 2 * prime - 1,
        "scale": scale,
        "D": BASE_MULTIPLIER * prime * scale,
        "center": center % prime,
        "cofactors": COFACTORS,
        "compressed": True,
        "rows": rows,
    }


def fraction_string(value: object) -> object:
    if isinstance(value, Fraction):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(key): fraction_string(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [fraction_string(item) for item in value]
    return value


def print_text(ledger: dict[str, object]) -> None:
    print(
        f"p={ledger['prime']} L={ledger['L']} D={ledger['D']} "
        f"scale={ledger['scale']} center={ledger['center']}"
    )
    for row in ledger["rows"]:  # type: ignore[index]
        assert isinstance(row, dict)
        eta = row["coarse_eta_to_next"]
        eta_r = row["coarse_eta_times_R"]
        print(
            f"a={row['cofactor']:>3} {row['kind']:<10} gap={row['gap']:<8} "
            f"moves={row['moves']:<10} moves/D={row['moves_over_D']} "
            f"R={row['R']} eta={eta if eta is not None else '-'} "
            f"eta*R={eta_r if eta_r is not None else '-'}"
        )
        print(f"  endpoints={row['endpoint_multiplicities']}")
        print(
            f"  core_gap={row['core_gap']} M={row['core_height']} "
            f"(q,v)=({row['core_shear_q']},{row['core_shear_v']}) "
            f"phases={row['semigroup_phase_counts']} floor={row['semigroup_phase_floor']} "
            f"phase_L1={row['semigroup_phase_l1']} "
            f"Hamming(actual,core)={row['distance_to_canonical_core']} "
            f"core_inversions={row['cumulative_core_gap_inversions']}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, action="append", help="target prime; repeatable")
    parser.add_argument("--scale", type=int, default=1, help="multiply D by this positive integer")
    parser.add_argument("--center", type=int, default=0, help="initial canonical endpoint center")
    parser.add_argument("--json", action="store_true", help="emit exact rational JSON")
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="run exact regressions over several primes, centers, and scales",
    )
    parser.add_argument(
        "--compressed",
        action="store_true",
        help="aggregate scale fibers exactly instead of allocating the full scaled word",
    )
    args = parser.parse_args()
    if args.self_test:
        cases = 0
        for prime in (5, 7, 11, 13, 17, 19, 23, 29, 31):
            for scale in (1, 2):
                for center in (0, 1, prime - 1):
                    run_ledger(prime, scale=scale, center=center)
                    compressed = run_compressed_ledger(prime, scale=scale, center=center)
                    literal = run_ledger(prime, scale=scale, center=center)
                    if fraction_string(compressed["rows"]) != fraction_string(literal["rows"]):
                        raise AssertionError("literal and compressed ledgers disagree")
                    cases += 1
        print(f"self-test: {cases} exact ledgers passed")
        return
    primes = args.prime or [5, 7, 11, 13, 17, 19, 23, 29, 31]
    runner = run_compressed_ledger if args.compressed else run_ledger
    ledgers = [runner(prime, scale=args.scale, center=args.center) for prime in primes]
    if args.json:
        print(json.dumps(fraction_string(ledgers), ensure_ascii=False, indent=2))
    else:
        for index, ledger in enumerate(ledgers):
            if index:
                print()
            print_text(ledger)


if __name__ == "__main__":
    main()
