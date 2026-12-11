"""Paid ordinary-move certificates for fundamental-gap compression.

This is an exact constructive engine, not an asymptotic compression claim.
No registered imports or writes. Each emitted pass has genuinely held 2g,3g.
"""
from fractions import Fraction


def member(apery, value):
    return value >= 0 and value >= apery[value % len(apery)]


def invariants(apery):
    q = len(apery)
    total = sum(apery) - q * (q - 1) // 2
    assert total % q == 0
    return max(apery) - q + 1, total // q


def fundamental_minima(apery):
    """All residuewise least fundamental gaps; larger ones are dominated."""
    q = len(apery)
    result = []
    for v in range(1, q):
        lower = max((apery[2 * v % q] + 1) // 2,
                    (apery[3 * v % q] + 2) // 3)
        g = v + max(0, (lower - v + q - 1) // q) * q
        if g < apery[v]:
            assert member(apery, 2 * g) and member(apery, 3 * g)
            result.append(g)
    return tuple(result)


def adjoin_fundamental(apery, gap):
    q = len(apery)
    if member(apery, gap) or not member(apery, 2 * gap) or not member(apery, 3 * gap):
        raise ValueError("a genuine fundamental gap is required")
    v = gap % q
    result = tuple(min(apery[r], gap + apery[(r - v) % q]) for r in range(q))
    old_c, old_g = invariants(apery)
    new_c, new_g = invariants(result)
    assert new_c <= old_c and new_g < old_g
    return result, old_g - new_g


def packing_interval(apery, gap, search_limit=None):
    """Best witnessed forbidden-distance interval in the searched window.

    A limited window yields a valid certificate, never a claim of optimality.
    The baseline 1/2 follows from the actual 2g,3g held conditions.
    """
    if not member(apery, 2 * gap) or not member(apery, 3 * gap):
        raise ValueError("held matching parents required")
    stop = gap if search_limit is None else min(gap, search_limit)
    best, best_interval = Fraction(1, 2), None
    d = 1
    while d <= stop:
        if not (member(apery, gap - d) and member(apery, gap + d)):
            d += 1
            continue
        a = b = d
        while b < stop and member(apery, gap - b - 1) and member(apery, gap + b + 1):
            b += 1
        price = Fraction(a, a + b)
        if price < best:
            best, best_interval = price, (a, b)
        d = b + 1
    return best, best_interval


def compression(q, target_conductor, max_steps=1000, weighted=True):
    if type(q) is not int or q < 2 or target_conductor < 1:
        raise ValueError("q>=2 and positive target required")
    apery = tuple(r * (q + 1) for r in range(q))
    steps = []
    total = Fraction(0)
    while invariants(apery)[0] > target_conductor:
        if len(steps) >= max_steps:
            return dict(status="UNKNOWN",reason="step budget",steps=tuple(steps),price=total)
        best = None
        for gap in fundamental_minima(apery):
            after, gain = adjoin_fundamental(apery, gap)
            price, interval = packing_interval(apery, gap, q - 1)
            score = Fraction(gain) / price if weighted else Fraction(gain)
            key = (score, -invariants(after)[0], -gap)
            if best is None or key > best[0]:
                best = (key, gap, after, gain, price, interval)
        assert best is not None
        _, gap, after, gain, price, interval = best
        steps.append(dict(gap=gap,price=price,interval=interval,
                          before=invariants(apery),after=invariants(after),genus_drop=gain))
        total += price
        apery = after
    return dict(status="CERTIFIED_FINITE_PARAMETER_COMPRESSION",q=q,
                entry=(q,q+1),conductor=invariants(apery)[0],genus=invariants(apery)[1],
                apery=apery,steps=tuple(steps),word=tuple(s["gap"] for s in steps),
                price=total,passes=len(steps),
                scope="For ALL N and ALL genuinely retained ordinary inputs: W<=N*price, "
                      "C<=N*(price+passes), B<=N*passes. No sub-log-squared growth claim.")


def check_certificate(q, steps):
    apery = tuple(r * (q + 1) for r in range(q))
    total = Fraction(0)
    for step in steps:
        g = step["gap"]
        if not member(apery, 2 * g) or not member(apery, 3 * g):
            return False
        price = step["price"]
        interval = step["interval"]
        if interval is None:
            if price != Fraction(1, 2):
                return False
        else:
            a,b = interval
            if not 1 <= a <= b <= g or price != Fraction(a,a+b):
                return False
            if any(not (member(apery,g-d) and member(apery,g+d)) for d in range(a,b+1)):
                return False
        apery,gain = adjoin_fundamental(apery,g)
        if invariants(apery) != step["after"] or gain != step["genus_drop"]:
            return False
        total += price
    return total, apery
