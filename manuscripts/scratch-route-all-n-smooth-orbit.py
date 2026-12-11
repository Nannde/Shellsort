"""Exact same-orbit binary extremizers for every descending smooth pass.

No registered imports. Binary LOW=0/HIGH=1, ordinary exchange count.
Theorem is conditional on the genuinely held threshold semigroup at entry.
"""
from fractions import Fraction
from math import gcd


def smooth_below(h, p=2, r=3):
    if not (type(h) is int and h >= 1 and 2 <= p < r and gcd(p, r) == 1):
        raise ValueError("h positive and coprime 2 <= p < r required")
    out, pa = [], 1
    while pa < h:
        value = pa
        while value < h:
            out.append(value)
            value *= r
        pa *= p
    return tuple(sorted(out, reverse=True))


def threshold_data(h, p=2, r=3):
    missing = smooth_below(h, p, r)
    a, power = 0, 1
    while power < h:
        a, power = a + 1, power * p
    q, frontier = power, []
    rb, b = 1, 0
    while True:
        while a and rb * (p ** (a - 1)) >= h:
            a -= 1
        frontier.append((a, b, rb * p ** a))
        if not a:
            break
        b, rb = b + 1, rb * r
    digits = tuple((p ** (u[0] - v[0]), v[2])
                   for u, v in zip(frontier, frontier[1:]))
    maximum = sum((e - 1) * g for e, g in digits)
    moment = Fraction(sum((e * e - 1) * g * g for e, g in digits)
                      - q * q + 1, 24)
    delta = (p - 1) * (r - 1) // 2
    gamma = Fraction((p * p - 1) * (r * r - 1), 24)
    assert moment.denominator == gamma.denominator == 1
    c = maximum - q + 1
    assert c == 2 * delta * sum(missing)
    assert moment == gamma * sum(g * g for g in missing)
    return dict(p=p, r=r, h=h, q=q, frontier=tuple(frontier),
                digits=digits, delta=delta, gamma=int(gamma),
                conductor=c, moment=int(moment), missing=missing)


def hole_source(h, p=2, r=3, n=None, max_sites=200000):
    data = threshold_data(h, p, r)
    c, q = data["conductor"], data["q"]
    n = c if n is None else n
    if n < c or max(n, q) > max_sites:
        raise ValueError("length at least conductor and within output budget")
    values = [0]
    for radix, gap in data["digits"]:
        values = [x + digit * gap for x in values for digit in range(radix)]
    apery = [None] * q
    for value in values:
        assert apery[value % q] is None
        apery[value % q] = value
    binary = [1] * n
    for residue, boundary in enumerate(apery):
        for site in range(residue, boundary, q):
            binary[site] = 0
    return binary, data


def binary_pass(state, gap):
    moves = 0
    for i in range(gap, len(state)):
        j = i
        while j >= gap and state[j - gap] > state[j]:
            state[j - gap], state[j] = state[j], state[j - gap]
            j -= gap
            moves += 1
    return moves


def moment(state):
    zeroes = [i for i, value in enumerate(state) if not value]
    return sum(zeroes) - len(zeroes) * (len(zeroes) - 1) // 2


def orbit(h, p=2, r=3, n=None):
    state, data = hole_source(h, p, r, n)
    steps = []
    for gap in data["missing"]:
        before = moment(state)
        moves = binary_pass(state, gap)
        after = moment(state)
        assert moves == data["gamma"] * gap
        assert before - after == gap * moves
        steps.append((gap, moves, before, after))
    assert state == sorted(state)
    assert sum(s[1] for s in steps) == data["gamma"] * sum(data["missing"])
    return data, tuple(steps)


if __name__ == "__main__":
    for h in (2, 4, 8, 16, 32, 64, 128):
        data, steps = orbit(h)
        print(h, data["conductor"], data["moment"], sum(s[1] for s in steps))
