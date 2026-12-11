#!/usr/bin/env python3
"""Exhaustive verifier for the q=a+1 adjacent-cover transport theorem.

The verifier enumerates all old q-sorted binary states through their runner
heights in each common-g fiber.  It checks the endpoint composition, the
consecutive-block reference, exact Green-energy scaling, and the transport
bound.  It is a finite regression, not a proof of the general theorem.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def histogram(values: list[int], modulus: int) -> Counter[int]:
    result: Counter[int] = Counter()
    for value in values:
        result[value % modulus] += 1
    return result


def green_energy_from_divergence(
    divergence: list[int], step: int, normalizing_mass: int
) -> Fraction:
    """Return p^-1 ||Delta_step^-1(divergence/mass)||_2^2 exactly."""
    prime = len(divergence)
    if sum(divergence) != 0 or gcd(step, prime) != 1:
        raise ValueError("divergence must have mass zero and step must be invertible")
    potential = [0] * prime
    current = 0
    for _ in range(1, prime):
        following = (current + step) % prime
        potential[following] = potential[current] + divergence[following]
        current = following
    if potential[current] + divergence[0] != potential[0]:
        raise AssertionError("cycle recurrence did not close")
    total = sum(potential)
    numerator = sum((prime * value - total) ** 2 for value in potential)
    return Fraction(numerator, prime**3 * normalizing_mass**2)


def green_energy(
    starts: Counter[int], endpoints: Counter[int], step: int, mass: int, prime: int
) -> Fraction:
    divergence = [starts[c] - endpoints[c] for c in range(prime)]
    return green_energy_from_divergence(divergence, step, mass)


def one_fiber(
    heights: tuple[int, ...], a: int, common_length: int
) -> tuple[list[int], list[int], list[int], list[int]]:
    """Return new heights, d-composition, actual endpoints, reference endpoints."""
    q = a + 1
    zeros = {
        residue + q * level
        for residue, height in enumerate(heights)
        for level in range(height)
    }
    new_heights = [
        sum(position in zeros for position in range(residue, common_length, a))
        for residue in range(a)
    ]
    actual = [residue + a * new_heights[residue] for residue in range(a)]
    if a == 1:
        composition = [2]
        reference = [actual[0]]
    else:
        composition = [
            1 + new_heights[residue] - new_heights[residue + 1]
            for residue in range(a - 1)
        ]
        composition.append(2 + new_heights[-1] - new_heights[0])
        reference = [actual[0]] + [actual[0] - a + residue for residue in range(1, a)]
    return new_heights, composition, actual, reference


def verify_case(prime: int, a: int, fibers: int, periods: int) -> int:
    q = a + 1
    old_gap = fibers * q
    new_gap = fibers * a
    if gcd(prime, old_gap * new_gap) != 1:
        raise ValueError("prime must not divide either gap")
    # The factor p makes the ambient length divisible by p, as in D_L.
    common_length = prime * a * q * periods
    old_runner_length = common_length // q
    local_states = list(product(range(old_runner_length + 1), repeat=q))
    starts = histogram(list(range(new_gap)), prime)
    base_starts = histogram(list(range(fibers)), prime)
    checked = 0
    for state_by_fiber in product(local_states, repeat=fibers):
        actual_points: list[int] = []
        reference_points: list[int] = []
        base_points: list[int] = []
        actual_zero_counts = [0] * prime
        actual_total_zeros = 0
        for common_residue, heights in enumerate(state_by_fiber):
            new_heights, composition, actual, reference = one_fiber(
                heights, a, common_length
            )
            if min(composition) < 0 or sum(composition) != q:
                raise AssertionError((prime, a, fibers, periods, heights, composition))
            reference_composition = [2] + [1] * (a - 1)
            partial = 0
            reference_partial = 0
            for residue in range(a):
                if residue:
                    partial += composition[residue - 1]
                    reference_partial += reference_composition[residue - 1]
                displacement = -(partial - reference_partial)
                if actual[residue] - reference[residue] != a * displacement:
                    raise AssertionError("endpoint displacement formula failed")
                if abs(displacement) > q:
                    raise AssertionError("transport exceeded q new-gap steps")
            actual_points.extend(common_residue + fibers * value for value in actual)
            reference_points.extend(common_residue + fibers * value for value in reference)
            left_endpoint = reference[0] if a == 1 else reference[1]
            base_points.append(common_residue + fibers * left_endpoint)
            for runner, height in enumerate(new_heights):
                for level in range(height):
                    position = common_residue + fibers * (runner + a * level)
                    actual_zero_counts[position % prime] += 1
                    actual_total_zeros += 1

        actual_hist = histogram(actual_points, prime)
        reference_hist = histogram(reference_points, prime)
        base_hist = histogram(base_points, prime)
        base_energy = green_energy(
            base_starts, base_hist, fibers, fibers, prime
        )
        reference_energy = green_energy(
            starts, reference_hist, new_gap, new_gap, prime
        )
        zero_numerator = sum(
            (prime * count - actual_total_zeros) ** 2
            for count in actual_zero_counts
        )
        zero_energy = Fraction(zero_numerator, prime**3 * new_gap**2)
        actual_energy = green_energy(
            starts, actual_hist, new_gap, new_gap, prime
        )
        if actual_energy != zero_energy:
            raise AssertionError("finite endpoint and zero-count energies disagree")
        if reference_energy != base_energy / (a * a):
            raise AssertionError("block-convolution Green scaling failed")

        difference = [reference_hist[c] - actual_hist[c] for c in range(prime)]
        transport_energy = green_energy_from_divergence(
            difference, new_gap, new_gap
        )
        if transport_energy > Fraction(q, prime):
            raise AssertionError("Green transport exceeded q/p")
        checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=7)
    parser.add_argument("--a", type=int, default=3)
    parser.add_argument("--fibers", type=int, default=1)
    parser.add_argument("--periods", type=int, default=1)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        cases = ((5, 1, 2, 1), (5, 2, 1, 1), (7, 3, 1, 1))
        total = 0
        for case in cases:
            checked = verify_case(*case)
            print(f"case p={case[0]} a={case[1]} g={case[2]} T={case[3]}: {checked}")
            total += checked
        print(f"self-test: {total} old q-sorted states passed")
        return
    checked = verify_case(args.prime, args.a, args.fibers, args.periods)
    print(
        f"verified {checked} states for p={args.prime}, a={args.a}, "
        f"g={args.fibers}, periods={args.periods}"
    )


if __name__ == "__main__":
    main()
