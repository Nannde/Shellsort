"""Pure finite-size retained-order completion. No registered imports or writes.

This is a sufficient tail compiler, not a global Shellsort minimax oracle.
Input retained generators must actually be held. Acquisition is not free.
"""
from dataclasses import dataclass
from heapq import heappush, heappop


class ResourceUnknown(Exception):
    pass


def _positive_tuple(values):
    values = tuple(values)
    if any(type(x) is not int or x <= 0 for x in values):
        raise ValueError("positive integer generators required")
    return values


def apery(generators, max_modulus=10000):
    """Exact possibly-infinite Apéry thresholds; None means unreachable."""
    generators = _positive_tuple(generators)
    if not generators:
        return None
    q = min(generators)
    if q > max_modulus:
        raise ResourceUnknown("Apéry modulus budget")
    distances = [None] * q
    distances[0] = 0
    queue = [(0, 0)]
    while queue:
        distance, residue = heappop(queue)
        if distances[residue] != distance:
            continue
        for gap in generators:
            target = (residue + gap) % q
            candidate = distance + gap
            if distances[target] is None or candidate < distances[target]:
                distances[target] = candidate
                heappush(queue, (candidate, target))
    return tuple(distances)


def smooth_exponents(value):
    if type(value) is not int or value <= 0:
        raise ValueError("positive integer required")
    a = b = 0
    while value % 2 == 0:
        value //= 2
        a += 1
    while value % 3 == 0:
        value //= 3
        b += 1
    return (a, b) if value == 1 else None


@dataclass(frozen=True)
class Completion:
    n: int
    generators: tuple
    # Row b has exactly a_count missing smooth gaps 3**b * 2**a.
    rows: tuple
    membership_mode: str

    @property
    def pass_count(self):
        return sum(self.rows)

    def word(self, max_passes=100000):
        if self.pass_count > max_passes:
            raise ResourceUnknown("word output budget")
        return tuple(sorted((3**b * 2**a for b, count in enumerate(self.rows)
                             for a in range(count)), reverse=True))

    def bounds(self, max_passes=100000):
        word = self.word(max_passes=max_passes)
        moves = sum(matching_moves(self.n, gap) for gap in word)
        comparisons = sum(matching_comparisons(self.n, gap) for gap in word)
        scans = sum(self.n - gap for gap in word)
        return {"moves_upper": moves, "comparisons_upper": comparisons,
                "mandatory_scans": scans, "passes": len(word),
                "total_upper": moves + comparisons + scans}


def compile_completion(n, generators=(), max_rows=10000, max_modulus=10000):
    """All-N finite compiler. No cofinite/gcd=1 assumption is needed.

    Smooth generators use their exact exponent frontier without an Apéry
    array, even when their numerical minimum is astronomically large.
    """
    if type(n) is not int or n < 1:
        raise ValueError("positive array length required")
    generators = _positive_tuple(generators)
    powers3 = []
    power = 1
    while power < n:
        if len(powers3) >= max_rows:
            raise ResourceUnknown("row budget")
        powers3.append(power)
        power *= 3
    smooth = tuple(smooth_exponents(gap) for gap in generators)
    smooth_mode = all(item is not None for item in smooth)
    thresholds = None if smooth_mode else apery(generators, max_modulus)
    q = min(generators) if generators else None

    def held(value, a, b):
        if smooth_mode:
            return any(ai <= a and bi <= b for ai, bi in smooth)
        threshold = thresholds[value % q]
        return threshold is not None and value >= threshold

    rows = []
    for b, power3 in enumerate(powers3):
        # a_max is the first exponent giving a gap >= n.
        a_max = ((n - 1) // power3).bit_length()
        lo, hi = 0, a_max
        while lo < hi:
            mid = (lo + hi) // 2
            if held(power3 << mid, mid, b):
                hi = mid
            else:
                lo = mid + 1
        rows.append(lo)
    assert all(rows[b] >= rows[b + 1] for b in range(len(rows) - 1))
    return Completion(n, generators, tuple(rows),
                      "smooth-frontier" if smooth_mode else "apery-frontier")


def matching_moves(n, gap):
    if type(n) is not int or n < 0 or type(gap) is not int or gap <= 0:
        raise ValueError("nonnegative length and positive gap required")
    quotient, remainder = divmod(n, 2 * gap)
    return gap * quotient + max(0, remainder - gap)


def matching_comparisons(n, gap):
    if gap >= n:
        return 0
    return n - gap + matching_moves(n - gap, gap)


def chain_inversion_cap(n, gap):
    """Unrestricted successful-shift AND comparison upper for one pass."""
    quotient, remainder = divmod(n, gap)
    return (gap - remainder) * quotient * (quotient - 1) // 2 + remainder * quotient * (quotient + 1) // 2


def paid_prefix_upper(n, prefix, **limits):
    """Concrete original-input sorting word, paying every acquisition pass.

    The simple prefix chain caps may be replaced by any stronger proved
    SAME-prefix upper. They are never charged as a fresh image law.
    """
    prefix = _positive_tuple(prefix)
    completion = compile_completion(n, prefix, **limits)
    tail = completion.word()
    actual_prefix = tuple(gap for gap in prefix if gap < n)
    acquisition = sum(chain_inversion_cap(n, gap) for gap in actual_prefix)
    tail_bounds = completion.bounds()
    scans = sum(n - gap for gap in actual_prefix)
    total_upper = (2 * acquisition + tail_bounds["moves_upper"]
                   + tail_bounds["comparisons_upper"] + scans
                   + tail_bounds["mandatory_scans"])
    return {"word": actual_prefix + tail, "completion": completion,
            "moves_upper": acquisition + tail_bounds["moves_upper"],
            "comparisons_upper": acquisition + tail_bounds["comparisons_upper"],
            "mandatory_scans": scans + tail_bounds["mandatory_scans"],
            "total_upper": total_upper,
            "acquisition_upper_each_of_W_C": acquisition,
            "tail_bounds": tail_bounds}
