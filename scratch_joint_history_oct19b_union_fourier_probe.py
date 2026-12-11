"""Exact finite calibration for WF aggregate variance and character dissociation."""
from fractions import Fraction


def vf2(n):
    if n == 0:
        return 10000
    return (abs(n) & -abs(n)).bit_length() - 1


def character_average(order, frequency, residue, modulus):
    # Conditional character average is zero unless the high-bit subgroup
    # annihilates it. The remaining value is a root of unity. Keep its
    # exponent rather than make a floating point equality assertion.
    if frequency % (order // modulus):
        return None
    return (frequency * residue) % order


def aggregate_variance(order, strata, t):
    coeff = {}
    for residue in range(strata):
        for u in range(t):
            for v in range(t):
                exponent = character_average(order, 3**u - 3**v,
                                             residue, strata)
                if exponent is not None:
                    coeff[exponent] = coeff.get(exponent, 0) + 1
    # Sum over all strata of roots: paired exponents separated by
    # order/2 cancel exactly; the diagonal leaves strata*t.
    half = order // 2
    real_integer = coeff.get(0, 0) - coeff.get(half, 0)
    for k in range(1, half):
        assert coeff.get(k, 0) == coeff.get(k + half, 0)
    return real_integer


def dissociated(power, t):
    modulus = 1 << power
    values = {0}
    for s in range(t):
        weight = 3**s
        assert weight < modulus
        new = {v + sign * weight for v in values for sign in (-1, 0, 1)}
        # All balanced ternary sums are distinct as integers and cannot
        # hit a nonzero multiple when total absolute span < modulus.
        assert len(new) == 3 ** (s + 1)
        assert not any(v and v % modulus == 0 for v in new)
        values = new


if __name__ == '__main__':
    variances = high_orders = 0
    for t in range(1, 22):
        strata = 1 << ((8 * t - 1).bit_length())
        for power in range(strata.bit_length(), strata.bit_length() + 9):
            order = 1 << power
            assert aggregate_variance(order, strata, t) == strata * t
            variances += 1
    for t in range(1, 11):
        power = (3**t).bit_length()
        dissociated(power, t)
        high_orders += 1
    print({'exact_aggregate_variances': variances,
           'balanced_ternary_character_sets': high_orders, 'terminal': 0})
