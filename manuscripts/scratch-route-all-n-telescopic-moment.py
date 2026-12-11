"""Exact all-state binary moment support for nested smooth generators.

Pure, no registered imports. Provides a stronger whole-Pratt cut envelope;
does not claim an ordinary successful-move O(N sqrt(log N)) bound.
"""
from fractions import Fraction
from math import isqrt


class ResourceUnknown(Exception):
    pass


def threshold_box(h, max_rows=10000):
    if type(h) is not int or h < 1:
        raise ValueError("positive threshold required")
    frontier = []
    b, power3 = 0, 1
    while True:
        if len(frontier) >= max_rows:
            raise ResourceUnknown("frontier row budget")
        a = ((h - 1) // power3).bit_length()
        frontier.append((a, b, power3 << a))
        if a == 0:
            break
        b += 1
        power3 *= 3
    q = frontier[0][2]
    digits = []
    maximum = 0
    variance = Fraction(0)
    for old, new in zip(frontier, frontier[1:]):
        e = 1 << (old[0] - new[0])
        g = new[2]
        digits.append((e, g))
        maximum += (e - 1) * g
        variance += Fraction((e * e - 1) * g * g, 12)
    moment = variance / 2 - Fraction(q * q - 1, 24)
    if moment.denominator != 1:
        raise ArithmeticError("nonintegral exact moment support")
    return {"q": q, "frontier": tuple(frontier), "digits": tuple(digits),
            "variance_support": variance, "moment_support": int(moment),
            "conductor": maximum - q + 1, "apery_max": maximum}


def apery_binary_attainer(h, max_sites=10000):
    data = threshold_box(h)
    q, c = data["q"], data["conductor"]
    if q > max_sites or c > max_sites:
        raise ResourceUnknown("ordinary attainer output budget")
    values = [0]
    for radix, gap in data["digits"]:
        values = [old + digit * gap for old in values for digit in range(radix)]
    apery = [0] * q
    for value in values:
        apery[value % q] = value
    # LOW=0, HIGH=1. Every relevant LOW site is below c.
    binary = [1] * c
    for residue, boundary in enumerate(apery):
        for site in range(residue, boundary, q):
            binary[site] = 0
    return tuple(binary), tuple(apery), data


def full_pratt_word(n, max_passes=100000):
    if type(n) is not int or n < 1:
        raise ValueError("positive length required")
    gaps = []
    power2 = 1
    while power2 < n:
        value = power2
        while value < n:
            if len(gaps) >= max_passes:
                raise ResourceUnknown("word output budget")
            gaps.append(value)
            value *= 3
        power2 *= 2
    return tuple(sorted(gaps, reverse=True))


def exact_cut_envelope(n, initial_moment, max_passes=100000):
    if type(n) is not int or n < 1 or type(initial_moment) is not int or not 0 <= initial_moment <= n * n // 4:
        raise ValueError("infeasible binary initial moment")
    word = full_pratt_word(n, max_passes)
    if not word:
        return Fraction(0)
    total = Fraction(initial_moment, word[0])
    for gap, next_gap in zip(word, word[1:]):
        support = threshold_box(gap)["moment_support"]
        total += min(initial_moment, support) * (Fraction(1, next_gap) - Fraction(1, gap))
    return total


def elementary_uniform_cut_bound(initial_moment):
    """Conservative integer O(sqrt(M log(M+2))) all-N bound."""
    if type(initial_moment) is not int or initial_moment < 0:
        raise ValueError("nonnegative integer moment required")
    if not initial_moment:
        return 0
    product = initial_moment * (initial_moment + 1).bit_length()
    root = isqrt(product)
    if root * root < product:
        root += 1
    return 64 * root
