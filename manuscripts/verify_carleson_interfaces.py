"""Finite regressions for the current Shellsort Carleson interfaces.

This checker is not an asymptotic proof.  It exactly checks the discrete
identities used by Sections 17--31 of
scratch-chebyshev-prime-weighted-critical-refresh.md and Sections 7--12 of
scratch-rank-residue-haar-carleson.md.  The general nonnested check samples the
first 256 height vectors in each finite parameter cell.  The analytic
phase-error upper bound is only a floating-point diagnostic; its proof is the
root-of-unity argument in Section 20, not this program.
"""

from __future__ import annotations

import argparse
import itertools
import math
from collections import Counter
from fractions import Fraction
from typing import Iterable, Sequence


def centered_dirac_green_energy(prime: int, height: int, endpoint: int = 0) -> Fraction:
    """Return R_p for the unique centered solution Delta_h Z=S-h delta_e."""
    if math.gcd(prime, height) != 1:
        raise ValueError("the cover height must be coprime to the prime")
    starts = [
        height // prime + int(residue < height % prime)
        for residue in range(prime)
    ]
    source = [
        Fraction(starts[residue] - (height if residue == endpoint else 0), height)
        for residue in range(prime)
    ]
    order = [(endpoint + step * height) % prime for step in range(prime)]
    profile = [Fraction(0) for _ in range(prime)]
    for step in range(1, prime):
        profile[order[step]] = profile[order[step - 1]] + source[order[step]]
    mean = sum(profile, Fraction(0)) / prime
    return sum(((value - mean) ** 2 for value in profile), Fraction(0)) / prime


def verify_nested_transfer() -> int:
    """Check the exact affine endpoint law on a finite parameter box."""
    checks = 0
    for prime in (3, 5, 7, 11, 13):
        for new_height in range(1, 24):
            for ratio in range(2, 10):
                old_height = ratio * new_height
                if math.gcd(prime, old_height) != 1:
                    continue
                inverse = pow(old_height, -1, prime)
                for endpoint in range(prime):
                    heights = [
                        ((endpoint - residue) * inverse) % prime
                        for residue in range(old_height)
                    ]
                    expected = (
                        endpoint
                        - new_height * (ratio - 1) * pow(2, -1, prime)
                    ) % prime
                    for anchor in range(new_height):
                        new_zero_height = sum(
                            heights[anchor + step * new_height]
                            for step in range(ratio)
                        )
                        actual = (anchor + new_zero_height * new_height) % prime
                        if actual != expected:
                            raise AssertionError(
                                (prime, new_height, ratio, endpoint, anchor, actual, expected)
                            )
                        checks += 1
    return checks


def verify_nonnested_transfer() -> int:
    """Sample the general chain-intersection ceiling and beta remainder laws."""
    checks = 0
    for old_gap in range(2, 13):
        for new_gap in range(2, 13):
            common = math.gcd(old_gap, new_gap)
            old_quotient = old_gap // common
            new_quotient = new_gap // common
            if old_quotient == 1 or new_quotient == 1:
                # Nested cases are already covered above; keep genuinely sheared cells here.
                continue
            terminal = math.lcm(old_gap, new_gap) * 4
            maximum_height = terminal // old_gap
            height_vectors = itertools.product(range(maximum_height + 1), repeat=old_gap)
            for vector_index, heights in enumerate(height_vectors):
                if vector_index >= 256:
                    break
                bits = [1] * terminal
                for residue, zero_height in enumerate(heights):
                    for step in range(zero_height):
                        bits[residue + step * old_gap] = 0
                for anchor in range(new_gap):
                    direct = sum(
                        bits[position] == 0
                        for position in range(anchor, terminal, new_gap)
                    )
                    formula = 0
                    for residue in range(anchor % common, old_gap, common):
                        alpha = next(
                            step
                            for step in range(new_quotient)
                            if (residue + step * old_gap - anchor) % new_gap == 0
                        )
                        zero_height = heights[residue]
                        count = (zero_height - alpha + new_quotient - 1) // new_quotient
                        count = max(0, count)
                        beta = (alpha - zero_height) % new_quotient
                        remainder_form = (
                            zero_height - alpha + beta
                        ) // new_quotient
                        if count != remainder_form:
                            raise AssertionError("the beta remainder form missed the ceiling")
                        formula += count
                    if direct != formula:
                        raise AssertionError(
                            (old_gap, new_gap, heights, anchor, direct, formula)
                        )
                    checks += 1
    return checks


def numerical_semigroup_gaps(first: int, second: int) -> list[int]:
    """Return the positive gaps of a coprime two-generator semigroup."""
    conductor = (first - 1) * (second - 1)
    gaps: list[int] = []
    for value in range(1, conductor):
        represented = any(
            value >= coefficient * first
            and (value - coefficient * first) % second == 0
            for coefficient in range(value // first + 1)
        )
        if not represented:
            gaps.append(value)
    return gaps


def canonical_shear_endpoints(
    prime: int,
    common_gap: int,
    old_quotient: int,
    new_quotient: int,
    center: int = 0,
) -> Counter[int]:
    """Evaluate (19.4) for the canonical Dirac sawtooth."""
    old_gap = common_gap * old_quotient
    new_gap = common_gap * new_quotient
    inverse_old_gap = pow(old_gap, -1, prime)
    inverse_old_quotient = pow(old_quotient, -1, new_quotient)
    endpoints: Counter[int] = Counter()
    for anchor in range(new_gap):
        anchor_fiber = anchor % common_gap
        fiber_slot = anchor // common_gap
        new_zero_height = 0
        for old_slot in range(old_quotient):
            residue = anchor_fiber + old_slot * common_gap
            zero_height = ((center - residue) * inverse_old_gap) % prime
            alpha = (
                (fiber_slot - old_slot) * inverse_old_quotient
            ) % new_quotient
            new_zero_height += (
                zero_height - alpha + new_quotient - 1
            ) // new_quotient
        endpoints[(anchor + new_gap * new_zero_height) % prime] += 1
    return endpoints


def semigroup_phase_endpoints(
    prime: int,
    common_gap: int,
    old_quotient: int,
    new_quotient: int,
    center: int = 0,
) -> Counter[int]:
    gaps = numerical_semigroup_gaps(prime, old_quotient)
    residue_counts = [0 for _ in range(new_quotient)]
    for gap in gaps:
        residue_counts[gap % new_quotient] += 1
    endpoints: Counter[int] = Counter()
    for residue, count in enumerate(residue_counts):
        endpoint = (
            center + common_gap * (residue + new_quotient * count)
        ) % prime
        endpoints[endpoint] += common_gap
    return endpoints


def prime_green_energy(prime: int, height: int, endpoints: Counter[int]) -> Fraction:
    starts = [
        height // prime + int(residue < height % prime)
        for residue in range(prime)
    ]
    source = [
        Fraction(starts[residue] - endpoints[residue], height)
        for residue in range(prime)
    ]
    order = [(step * height) % prime for step in range(prime)]
    profile = [Fraction(0) for _ in range(prime)]
    for step in range(1, prime):
        profile[order[step]] = profile[order[step - 1]] + source[order[step]]
    mean = sum(profile, Fraction(0)) / prime
    return sum(((value - mean) ** 2 for value in profile), Fraction(0)) / prime


def verify_arbitrary_adjacent_smoothing() -> int:
    """Regress the arbitrary-state q=a+1 endpoint composition from Section 31.

    The two small cells below are exhaustive, including all-zero and all-one
    old runners.  The much larger independent verifier performs the broader
    audit quoted in the research note; this integration check is deliberately
    kept small enough for the default all-interface run.
    """

    checks = 0
    cases = (
        # (prime, a, common fibers, periods, expected states)
        (5, 1, 2, 1, 1296),
        (5, 2, 1, 1, 1331),
    )
    for prime, a, common_gap, periods, expected_states in cases:
        q = a + 1
        old_gap = common_gap * q
        new_gap = common_gap * a
        terminal = prime * common_gap * a * q * periods
        old_runner_length = terminal // old_gap
        common_length = terminal // common_gap
        local_states = itertools.product(
            range(old_runner_length + 1), repeat=q
        )
        local_states = tuple(local_states)
        starts = Counter(residue % prime for residue in range(new_gap))
        base_starts = Counter(residue % prime for residue in range(common_gap))
        case_checks = 0

        for states in itertools.product(local_states, repeat=common_gap):
            actual_points: list[int] = []
            reference_points: list[int] = []
            base_points: list[int] = []
            maximum_transport = 0

            for common_residue, heights in enumerate(states):
                # This direct finite count is independent of the closed form.
                zeros = {
                    residue + q * level
                    for residue, height in enumerate(heights)
                    for level in range(height)
                }
                new_heights = [
                    sum(
                        position in zeros
                        for position in range(residue, common_length, a)
                    )
                    for residue in range(a)
                ]

                # Closed form L_j=M+n_j, with 0 <= n_j <= q.
                quotients = [height // a for height in heights]
                remainders = [height % a for height in heights]
                common_height = sum(quotients)
                closed_heights = []
                for residue in range(a):
                    boundary = sum(
                        (residue - old_residue) % a < remainder
                        for old_residue, remainder in enumerate(remainders)
                    )
                    if not 0 <= boundary <= q:
                        raise AssertionError("adjacent-cover boundary count escaped [0,q]")
                    closed_heights.append(common_height + boundary)
                if new_heights != closed_heights:
                    raise AssertionError("the adjacent-cover height formula failed")

                actual = [
                    residue + a * new_heights[residue]
                    for residue in range(a)
                ]
                composition = [
                    1 + new_heights[residue] - new_heights[residue + 1]
                    for residue in range(a - 1)
                ]
                composition.append(2 + new_heights[-1] - new_heights[0])
                if min(composition) < 0 or sum(composition) != q:
                    raise AssertionError("the finite closing composition failed")

                if a == 1:
                    reference = actual[:]
                else:
                    reference = [actual[0]] + [
                        actual[0] - a + residue for residue in range(1, a)
                    ]
                reference_composition = [2] + [1] * (a - 1)
                partial = 0
                reference_partial = 0
                for residue in range(a):
                    if residue:
                        partial += composition[residue - 1]
                        reference_partial += reference_composition[residue - 1]
                    displacement = -(partial - reference_partial)
                    if actual[residue] - reference[residue] != a * displacement:
                        raise AssertionError("the endpoint pairing formula failed")
                    maximum_transport = max(maximum_transport, abs(displacement))
                if maximum_transport > q:
                    raise AssertionError("an endpoint moved by more than q new-gap steps")

                actual_points.extend(
                    common_residue + common_gap * point for point in actual
                )
                reference_points.extend(
                    common_residue + common_gap * point for point in reference
                )
                block_left = reference[0] if a == 1 else reference[1]
                base_points.append(common_residue + common_gap * block_left)

            actual_hist = Counter(point % prime for point in actual_points)
            reference_hist = Counter(point % prime for point in reference_points)
            base_hist = Counter(point % prime for point in base_points)
            reference_energy = prime_green_energy(prime, new_gap, reference_hist)
            base_energy = prime_green_energy(prime, common_gap, base_hist)
            if reference_energy != base_energy / (a * a):
                raise AssertionError("the exact adjacent block scaling failed")

            difference = [
                reference_hist[residue] - actual_hist[residue]
                for residue in range(prime)
            ]
            if sum(difference):
                raise AssertionError("paired endpoint measures lost mass")
            potential = [0] * prime
            current = 0
            for _ in range(1, prime):
                following = (current + new_gap) % prime
                potential[following] = potential[current] + difference[following]
                current = following
            total = sum(potential)
            transport = Fraction(
                sum((prime * value - total) ** 2 for value in potential),
                prime**3 * new_gap**2,
            )
            if transport > Fraction(q, prime):
                raise AssertionError("the arbitrary-state Green transport bound failed")

            # Exercise the actual endpoint energy as well; the theorem's final
            # triangle bound is a consequence of the two exact checks above.
            prime_green_energy(prime, new_gap, actual_hist)
            case_checks += 1

        if case_checks != expected_states:
            raise AssertionError(("unexpected adjacent state count", case_checks))
        checks += case_checks
    return checks


def verify_semigroup_phase() -> int:
    """Exactly check (20.4), then diagnose its analytic upper bound in float."""
    checks = 0
    for prime in (3, 5, 7, 11, 13):
        for common_gap in range(1, 10):
            for old_quotient in range(1, 12):
                for new_quotient in range(2, 10):
                    if (
                        math.gcd(old_quotient, new_quotient) != 1
                        or math.gcd(
                            prime,
                            common_gap * old_quotient * new_quotient,
                        )
                        != 1
                    ):
                        continue
                    for center in range(prime):
                        direct = canonical_shear_endpoints(
                            prime,
                            common_gap,
                            old_quotient,
                            new_quotient,
                            center,
                        )
                        phase = semigroup_phase_endpoints(
                            prime,
                            common_gap,
                            old_quotient,
                            new_quotient,
                            center,
                        )
                        if direct != phase:
                            raise AssertionError(
                                (
                                    prime,
                                    common_gap,
                                    old_quotient,
                                    new_quotient,
                                    center,
                                    direct,
                                    phase,
                                )
                            )
                        energy = float(
                            prime_green_energy(
                                prime,
                                common_gap * new_quotient,
                                direct,
                            )
                        )
                        error_constant = new_quotient * new_quotient / 2 + 1
                        upper_root = (
                            math.sqrt((prime * prime - 1) / (12 * prime * prime))
                            / new_quotient
                            + prime / (4 * common_gap * new_quotient)
                            + math.sqrt(error_constant / prime)
                        )
                        if energy > upper_root * upper_root + 1e-12:
                            raise AssertionError("the phase-error bound failed")
                        checks += 1
    return checks


def binary_gap_sort(bits: Sequence[int], gap: int) -> tuple[int, ...]:
    """Return the stable binary gap-sort, using only exact chain zero counts."""
    result = list(bits)
    for residue in range(gap):
        positions = list(range(residue, len(bits), gap))
        zero_count = sum(bits[position] == 0 for position in positions)
        for index, position in enumerate(positions):
            result[position] = int(index >= zero_count)
    return tuple(result)


def verify_repair_cell_identities() -> dict[str, int]:
    """Check the exact repair area and the two-cover formulas of Sections 26--27."""
    phase_checks = 0
    area_checks = 0
    orbit_checks = 0

    primes = (5, 7, 11, 13, 17, 19, 23, 29, 31)
    for prime in primes:
        for cofactor in (2, 4, 8, 16):
            if cofactor + 1 >= prime or prime % (cofactor + 1) == 0:
                continue

            first_gaps = numerical_semigroup_gaps(prime, cofactor + 1)
            first_counts = Counter(gap % cofactor for gap in first_gaps)
            expected_count = (prime - 1) // 2
            if any(first_counts[residue] != expected_count for residue in range(cofactor)):
                raise AssertionError("the first repair phase did not cancel exactly")

            repair_area = sum(
                1
                for gap in first_gaps
                for earlier in range(gap)
                if earlier % cofactor == gap % cofactor
                and earlier not in first_gaps
            )
            expected_area = (cofactor + 2) * (prime * prime - 1) // 24
            if repair_area != expected_area:
                raise AssertionError(
                    ("the canonical repair area formula failed", prime, cofactor)
                )
            area_checks += 1

            second_gaps = numerical_semigroup_gaps(prime, 2 * cofactor)
            modulus = cofactor + 1
            second_counts = [
                sum(gap % modulus == residue for gap in second_gaps)
                for residue in range(modulus)
            ]
            genus = (prime - 1) * (2 * cofactor - 1) // 2
            if any(
                abs(Fraction(count) - Fraction(genus, modulus)) > 3
                for count in second_counts
            ):
                raise AssertionError(
                    ("the special second-phase discrepancy failed", prime, cofactor)
                )
            phase_checks += 1

    # These small cells check the state-level claim, including the M_1 g_1
    # center shift that is invisible to translation-invariant Green energy.
    for prime, cofactor, common_gap, height_offset, center in (
        (5, 2, 1, 0, 0),
        (7, 2, 2, 1, 3),
        (11, 2, 1, 2, 5),
        (13, 4, 1, 0, 7),
        (17, 4, 2, 1, 4),
        (19, 8, 1, 0, 9),
    ):
        terminal = prime * 2 * cofactor * cofactor * (cofactor + 1) * common_gap
        old_gap = 2 * cofactor * (cofactor + 1) * common_gap
        repair_gap = 2 * cofactor * cofactor * common_gap
        core_gap = 2 * cofactor * common_gap
        final_gap = (cofactor + 1) * common_gap
        inverse_old = pow(old_gap, -1, prime)
        bits = [1] * terminal
        for residue in range(old_gap):
            zero_height = (
                height_offset + ((center - residue) * inverse_old) % prime
            )
            if zero_height > terminal // old_gap:
                raise AssertionError("the chosen canonical height is not feasible")
            for step in range(zero_height):
                bits[residue + step * old_gap] = 0

        after_repair = binary_gap_sort(bits, repair_gap)
        if binary_gap_sort(after_repair, core_gap) != after_repair:
            raise AssertionError("the first repair output was not exactly core-sorted")
        genus_first = cofactor * (prime - 1) // 2
        core_offset = height_offset * (cofactor + 1) + genus_first
        inverse_core = pow(core_gap, -1, prime)
        for residue in range(core_gap):
            actual_height = sum(
                after_repair[position] == 0
                for position in range(residue, terminal, core_gap)
            )
            expected_height = (
                core_offset + ((center - residue) * inverse_core) % prime
            )
            if actual_height != expected_height:
                raise AssertionError(
                    ("the exact core height formula failed", prime, cofactor, residue)
                )

        after_final = binary_gap_sort(after_repair, final_gap)
        actual_endpoints: Counter[int] = Counter()
        for residue in range(final_gap):
            zero_height = sum(
                after_final[position] == 0
                for position in range(residue, terminal, final_gap)
            )
            actual_endpoints[(residue + zero_height * final_gap) % prime] += 1
        core_center = (center + core_offset * core_gap) % prime
        expected_endpoints = semigroup_phase_endpoints(
            prime,
            common_gap,
            2 * cofactor,
            cofactor + 1,
            core_center,
        )
        if actual_endpoints != expected_endpoints:
            raise AssertionError(
                (
                    "the corrected two-cover endpoint formula failed",
                    prime,
                    cofactor,
                    actual_endpoints,
                    expected_endpoints,
                )
            )
        orbit_checks += 1

    return {
        "canonical_repair_area_checks": area_checks,
        "special_second_phase_checks": phase_checks,
        "two_cover_binary_orbit_checks": orbit_checks,
    }


def critical_obstruction_denominators(prime: int) -> tuple[int, int, list[int], list[int]]:
    """Construct the denominator family from Section 18."""
    terminal = prime * (1 << prime)
    depth = math.floor(math.log2(prime / 4))
    covers = [prime * (1 << (1 << level)) for level in range(depth + 1)]
    powers = {1 << exponent for exponent in range(1, prime + 1)}
    terminal_fillers = {
        prime * (1 << exponent)
        for exponent in range(prime - math.ceil(math.log2(prime)), prime + 1)
    }
    denominators = sorted(powers | {prime, terminal} | set(covers) | terminal_fillers)
    return terminal, depth, covers, denominators


def verify_critical_obstruction_ledgers(primes: Iterable[int]) -> list[dict[str, object]]:
    reports: list[dict[str, object]] = []
    for prime in primes:
        terminal, depth, covers, denominators = critical_obstruction_denominators(prime)
        if denominators[-1] != terminal or any(terminal % value for value in denominators):
            raise AssertionError("every denominator must divide the terminal")
        if any(right > 2 * left for left, right in zip(denominators, denominators[1:])):
            raise AssertionError("the powers-of-two backbone must keep ratios at most two")
        if len(denominators) > prime + 3 * math.ceil(math.log2(prime)) + 10:
            raise AssertionError("the finite pass count exceeded the stated O(p) ledger")

        rectangle_sum = Fraction(0)
        selected = 0
        minimum_eta = Fraction(1)
        minimum_energy = Fraction(1)
        centers = [0]
        for current, following in zip(covers, covers[1:]):
            ratio = following // current
            following_height = terminal // following
            next_center = (
                centers[-1]
                - following_height * (ratio - 1) * pow(2, -1, prime)
            ) % prime
            centers.append(next_center)
        for level in range(1, depth):
            cover = covers[level]
            following = covers[level + 1]
            if following != cover * cover // prime:
                raise AssertionError("the critical recurrence must hold exactly")
            birth = next(value for value in denominators if value > cover and value % prime)
            death = next(value for value in denominators if value > birth and value % prime == 0)
            if not cover < birth < 2 * cover or death != following:
                raise AssertionError("the selected episode has the wrong birth or death")
            eta = Fraction((death - birth) * prime, cover * cover)
            if eta <= Fraction(1, 2):
                raise AssertionError("every selected episode must be half-efficient")
            height = terminal // cover
            energy = centered_dirac_green_energy(
                prime,
                height,
                centers[level],
            )
            rectangle_sum += eta * energy
            minimum_eta = min(minimum_eta, eta)
            minimum_energy = min(minimum_energy, energy)
            selected += 1

        if selected and rectangle_sum <= Fraction(selected, 26):
            raise AssertionError("the exact rectangle sum missed the theorem's lower bound")
        reports.append(
            {
                "prime": prime,
                "terminal_bits": terminal.bit_length(),
                "passes": len(denominators),
                "selected_episodes": selected,
                "minimum_eta": float(minimum_eta),
                "minimum_energy": float(minimum_energy),
                "rectangle_sum": float(rectangle_sum),
            }
        )
    return reports


def interval_tree(left: int, right: int) -> list[tuple[int, int, int]]:
    if right - left <= 1:
        return []
    middle = (left + right) // 2
    return (
        [(left, middle, right)]
        + interval_tree(left, middle)
        + interval_tree(middle, right)
    )


def insertion_pass(values: Sequence[int], gap: int) -> tuple[tuple[int, ...], list[tuple[int, int]]]:
    state = list(values)
    swaps: list[tuple[int, int]] = []
    for residue in range(gap):
        for position in range(residue + gap, len(state), gap):
            cursor = position
            while cursor >= residue + gap and state[cursor - gap] > state[cursor]:
                swaps.append((state[cursor - gap], state[cursor]))
                state[cursor - gap], state[cursor] = state[cursor], state[cursor - gap]
                cursor -= gap
    return tuple(state), swaps


def verify_rank_lca(maximum_n: int = 8) -> int:
    """Exhaustively check unique LCA charging on small permutation orbits."""
    permutations_checked = 0
    for size in range(2, maximum_n + 1):
        nodes = interval_tree(0, size)
        for permutation in itertools.permutations(range(size)):
            state = permutation
            total_moves = 0
            node_moves = [0 for _ in nodes]
            gaps = sorted({max(1, size // 2), max(1, size // 3), 1}, reverse=True)
            for gap in gaps:
                state, swaps = insertion_pass(state, gap)
                total_moves += len(swaps)
                for high, low in swaps:
                    hits = [
                        index
                        for index, (left, middle, right) in enumerate(nodes)
                        if left <= low < middle <= high < right
                    ]
                    if len(hits) != 1:
                        raise AssertionError((size, high, low, hits))
                    node_moves[hits[0]] += 1
            if sum(node_moves) != total_moves:
                raise AssertionError("rank-LCA charges must reconstruct the actual moves")
            permutations_checked += 1
    return permutations_checked


def verify_three_color_nonautonomy() -> None:
    first = (2, 1, 0, 5, 4, 3, 6, 7)
    second = (2, 4, 0, 5, 1, 3, 6, 7)

    def signed_projection(values: Sequence[int]) -> tuple[int, ...]:
        return tuple(1 if value == 2 else -1 if value == 3 else 0 for value in values)

    if signed_projection(first) != signed_projection(second):
        raise AssertionError("the witness inputs need the same three-color projection")
    first_after, _ = insertion_pass(first, 4)
    second_after, _ = insertion_pass(second, 4)
    if signed_projection(first_after) == signed_projection(second_after):
        raise AssertionError("the three-color projection unexpectedly became autonomous")


def node_inversions(colors: Sequence[int]) -> int:
    right_seen = 0
    total = 0
    for color in colors:
        if color == 2:
            right_seen += 1
        elif color == 1:
            total += right_seen
    return total


def verify_four_color_bellman(maximum_length: int = 7) -> int:
    """Exhaustively check the six-case swap law from Section 11."""
    checks = 0
    for length in range(2, maximum_length + 1):
        for colors in itertools.product(range(4), repeat=length):
            before = node_inversions(colors)
            for left in range(length):
                for right in range(left + 1, length):
                    high = colors[left]
                    low = colors[right]
                    if high <= low:
                        continue
                    middle_left = sum(color == 1 for color in colors[left + 1 : right])
                    middle_right = sum(color == 2 for color in colors[left + 1 : right])
                    predicted = (
                        int(high == 2) * int(low == 1)
                        - int(low == 2) * int(high == 1)
                        + (int(high == 2) - int(low == 2)) * middle_left
                        + (int(low == 1) - int(high == 1)) * middle_right
                    )
                    swapped = list(colors)
                    swapped[left], swapped[right] = swapped[right], swapped[left]
                    actual = before - node_inversions(swapped)
                    if actual != predicted:
                        raise AssertionError((colors, left, right, actual, predicted))
                    checks += 1
    return checks


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-rank-n", type=int, default=8)
    args = parser.parse_args()

    nested_checks = verify_nested_transfer()
    nonnested_checks = verify_nonnested_transfer()
    semigroup_phase_checks = verify_semigroup_phase()
    adjacent_smoothing_checks = verify_arbitrary_adjacent_smoothing()
    repair_cell_checks = verify_repair_cell_identities()
    obstruction_reports = verify_critical_obstruction_ledgers((17, 67, 257, 1021))
    permutations_checked = verify_rank_lca(args.maximum_rank_n)
    verify_three_color_nonautonomy()
    four_color_checks = verify_four_color_bellman()
    print(
        {
            "nested_endpoint_checks": nested_checks,
            "nonnested_sampled_chain_checks": nonnested_checks,
            "semigroup_phase_exact_checks": semigroup_phase_checks,
            "arbitrary_adjacent_smoothing_states": adjacent_smoothing_checks,
            "repair_cell_checks": repair_cell_checks,
            "phase_bound_float_diagnostic": "passed",
            "critical_obstruction_ledgers": obstruction_reports,
            "rank_lca_permutations": permutations_checked,
            "three_color_nonautonomy": "passed",
            "four_color_bellman_checks": four_color_checks,
        }
    )


if __name__ == "__main__":
    main()
