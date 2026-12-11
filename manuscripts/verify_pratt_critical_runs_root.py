"""Independent finite verification of critical Pratt run transitions.

Bands come from semigroup DP, not the agent affine constructor. The asymptotic
theorem uses martingale convergence; these checks audit its exact identities.
"""
from collections import Counter
from fractions import Fraction
from collections import defaultdict


def smooth_below(limit):
    numbers = set()
    two = 1
    while two < limit:
        number = two
        while number < limit:
            numbers.add(number)
            number *= 3
        two *= 2
    return sorted(numbers)


def semigroup(limit, coins):
    mask = bytearray(limit)
    mask[0] = 1
    for coin in coins:
        for endpoint in range(coin, limit):
            mask[endpoint] |= mask[endpoint-coin]
    return mask


def exact_band(h, exponent_sum):
    limit = h*(1+4*exponent_sum)+1
    coins = smooth_below(limit)
    new = semigroup(limit, [q for q in coins if q >= h])
    old = semigroup(limit, [q for q in coins if q > h])
    return [u for u in range(1, limit) if new[u] and not old[u]]


def next_power(h, prime):
    power = 1
    while power <= h:
        power *= prime
    return power


def histogram(band, modulus):
    runs = {}
    for endpoint in band:
        runs.setdefault(endpoint % modulus, []).append(endpoint)
    lengths = Counter({0: modulus-len(runs)})
    for run in runs.values():
        assert run == list(range(run[0], run[-1]+1, modulus))
        lengths[len(run)] += 1
    return lengths


def stopped_trees():
    checks = 0
    for prime, other in ((2, 3), (3, 2)):
        for barrier in (3, 4, 6):
            # key: (run length, active count, elapsed steps, frozen Z or None)
            states = {(0, 0, 0, Fraction(0)): Fraction(other-1, other),
                      (1, 0, 0, Fraction(other) if other >= barrier else None):
                      Fraction(1, other)}
            old_mass, old_modulus = 1, other
            total_variance = Fraction(0)
            for depth in range(1, 9):
                mass = prime**depth
                modulus = next_power(mass, other)
                split = modulus//old_modulus
                old_mean = Fraction(old_mass, old_modulus)
                mean = Fraction(mass, modulus)
                following = defaultdict(Fraction)
                for (length, active_count, elapsed, frozen), weight in states.items():
                    if frozen is not None:
                        following[length, active_count, elapsed, frozen] += weight
                        continue
                    old_z = Fraction(length)/old_mean
                    quotient, remainder = divmod(length, split)
                    active = int(split > 1 and remainder > 0)
                    variance = Fraction(0)
                    conditional_mean = Fraction(0)
                    for part, multiplicity in ((quotient, split-remainder),
                                               (quotient+1, remainder)):
                        if not multiplicity:
                            continue
                        chance = Fraction(multiplicity, split)
                        child = prime*part
                        new_z = Fraction(child)/mean
                        jump = new_z-old_z
                        assert abs(jump) < 6
                        variance += chance*jump**2
                        conditional_mean += chance*new_z
                        stop = new_z if new_z == 0 or new_z >= barrier else None
                        following[child, active_count+active, depth, stop] += weight*chance
                    assert conditional_mean == old_z
                    assert variance >= Fraction(4, 9)*active
                    total_variance += weight*variance
                states = following
                first = second = active_mean = Fraction(0)
                for (length, active_count, elapsed, frozen), weight in states.items():
                    z = frozen if frozen is not None else Fraction(length)/mean
                    assert 0 <= z <= barrier+6
                    # A slightly weaker integer calendar bound avoids float logs.
                    assert elapsed <= 2*(barrier.bit_length()+3)*(active_count+1)
                    first += weight*z
                    second += weight*z*z
                    active_mean += weight*active_count
                assert first == 1
                assert second == other+total_variance
                assert second <= barrier+6
                assert active_mean <= Fraction(9, 4)*(barrier+6)
                old_mass, old_modulus = mass, modulus
                checks += 1
    return checks


def main():
    transitions = rational_conditions = bands = 0
    for prime, other, last in ((2, 3, 7), (3, 2, 5)):
        old_modulus = other
        old_histogram = Counter({0: other-1, 1: 1})
        old_mass = 1
        for depth in range(1, last+1):
            mass = prime**depth
            modulus = next_power(mass, other)
            split = modulus//old_modulus
            band = exact_band(mass, depth)
            assert len(band) == mass
            actual = histogram(band, modulus)
            predicted = Counter()
            old_mean = Fraction(old_mass, old_modulus)
            mean = Fraction(mass, modulus)
            for length, count in old_histogram.items():
                quotient, remainder = divmod(length, split)
                predicted[prime*quotient] += count*(split-remainder)
                predicted[prime*(quotient+1)] += count*remainder
                child_sum = (split-remainder)*prime*quotient
                child_sum += remainder*prime*(quotient+1)
                assert Fraction(child_sum, split)/mean == Fraction(length)/old_mean
                for child, multiplicity in ((prime*quotient, split-remainder),
                                            (prime*(quotient+1), remainder)):
                    if multiplicity and split > 1 and remainder:
                        jump = Fraction(child)/mean-Fraction(length)/old_mean
                        assert abs(jump) >= Fraction(prime, split)
                        rational_conditions += 1
            predicted += Counter()  # Remove zero multiplicity entries.
            assert actual == predicted
            assert sum(actual.values()) == modulus
            assert sum(length*count for length, count in actual.items()) == mass
            old_modulus, old_histogram, old_mass = modulus, actual, mass
            transitions += 1
    for h in smooth_below(145):
        remainder = h
        factors = 0
        for prime in (2, 3):
            while remainder % prime == 0:
                remainder //= prime
                factors += 1
        assert remainder == 1
        band = exact_band(h, factors)
        assert len(band) == h
        assert len({u % h for u in band}) == h
        assert max(band) <= h*(1+4*factors)
        bands += 1
    shell_cases = 0
    for size in (256, 1024, 4096, 16384):
        exponent = size.bit_length()-1
        cutoff = Fraction(size, 2*(1+4*exponent))
        selected = []
        a = 0
        while 2**a <= cutoff:
            b = 0
            while 2**a*3**(b+1) <= cutoff:
                b += 1
            h = 2**a*3**b
            assert cutoff/3 < h <= cutoff
            assert h*(1+4*(a+b)) <= size/2
            selected.append(h)
            a += 1
        assert len(selected) == len(set(selected))
        shell_cases += 1
    print(dict(semigroup_run_transitions=transitions,
               exact_active_jump_checks=rational_conditions,
               independent_complete_bands=bands, rational_shell_selections=shell_cases,
               exact_stopped_horizons=stopped_trees(), passed=True))


if __name__ == "__main__":
    main()
