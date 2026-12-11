"""Pure full-word rank-cut occupation bounds. No registered imports/writes.

The bounds concern binary cuts / rank-span weighted ordinary successes.
They MUST NOT be read as an O(N log N) distinct-key successful-move bound.
"""
from fractions import Fraction


class ResourceUnknown(Exception):
    pass


def smooth_threshold_generators(threshold, max_rows=100000):
    """Minimal generators of <2**a*3**b >= threshold> as (a,b,value)."""
    if type(threshold) is not int or threshold < 1:
        raise ValueError("positive integer threshold required")
    generators = []
    power3, b = 1, 0
    while True:
        if len(generators) >= max_rows:
            raise ResourceUnknown("frontier row budget")
        ratio_floor = (threshold - 1) // power3
        a = ratio_floor.bit_length()
        generators.append((a, b, power3 << a))
        if a == 0:
            return tuple(generators)
        power3 *= 3
        b += 1


def exact_pratt_conductor(threshold, max_rows=100000):
    """Exact symbolic conductor; no array of size the least generator.

    Telescopic Apéry box digits: 0 <= digit_i < 2**(a_(i-1)-a_i).
    """
    generators = smooth_threshold_generators(threshold, max_rows)
    q = generators[0][2]
    weighted = 0
    digits = []
    for previous, current in zip(generators, generators[1:]):
        ratio = 1 << (previous[0] - current[0])
        weighted += (ratio - 1) * current[2]
        digits.append((ratio, current[2]))
    return {"conductor": weighted - q + 1, "genus": (weighted - q + 1) // 2,
            "modulus": q, "apery_max": weighted,
            "digits": tuple(digits), "generators": generators}


def pratt_word(n, max_passes=100000):
    if type(n) is not int or n < 1:
        raise ValueError("positive integer length required")
    result = []
    power2 = 1
    while power2 < n:
        value = power2
        while value < n:
            if len(result) >= max_passes:
                raise ResourceUnknown("word output budget")
            result.append(value)
            value *= 3
        power2 *= 2
    return tuple(sorted(result, reverse=True))


def record_cut_envelope(initial_moment, word, conductor_caps, final_moment=0):
    """All-word upper on K, retaining the final-moment refund.

    A non-None conductor cap must be proved valid at the checkpoint AFTER
    that pass. None means no finite locality information is used. The
    caller may omit the final moment (zero) to discard its safe refund.
    """
    if type(initial_moment) is not int or initial_moment < 0:
        raise ValueError("nonnegative integer initial moment required")
    word, conductor_caps = tuple(word), tuple(conductor_caps)
    if len(word) != len(conductor_caps):
        raise ValueError("one checkpoint cap per actual pass required")
    if any(type(gap) is not int or gap < 1 for gap in word):
        raise ValueError("positive integer gaps required")
    if any(cap is not None and (type(cap) is not int or cap < 0) for cap in conductor_caps):
        raise ValueError("nonnegative conductor caps required")
    if final_moment < 0 or final_moment > initial_moment:
        raise ValueError("invalid final moment")
    if not word:
        return Fraction(0)
    record = word[0]
    upper = Fraction(initial_moment, record)
    for gap, cap in zip(word[1:], conductor_caps[:-1]):
        next_record = min(record, gap)
        stock = initial_moment if cap is None else min(initial_moment, cap * cap // 4)
        upper += stock * (Fraction(1, next_record) - Fraction(1, record))
        record = next_record
    return upper - Fraction(final_moment, record)


def pratt_cut_envelope(n, initial_moment, max_passes=100000):
    if type(n) is not int or n < 1 or not 0 <= initial_moment <= n * n // 4:
        raise ValueError("moment must be feasible for a binary cut of this length")
    word = pratt_word(n, max_passes)
    conductors = tuple(exact_pratt_conductor(gap)["conductor"] for gap in word)
    return record_cut_envelope(initial_moment, word, conductors)


def elementary_pratt_cut_upper(initial_moment):
    """Explicit O(sqrt(M)*log(M+2)) bound valid for every length.

    Bound is 64*ceil(sqrt(M))*bit_length(M+1), deliberately conservative.
    Uses no real logarithms, no finite-size extrapolation.
    """
    from math import isqrt
    if type(initial_moment) is not int or initial_moment < 0:
        raise ValueError("nonnegative integer moment required")
    if initial_moment == 0:
        return 0
    root = isqrt(initial_moment)
    if root * root < initial_moment:
        root += 1
    return 64 * root * (initial_moment + 1).bit_length()
