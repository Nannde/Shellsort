"""Exact rational verification of the six-region four-count certificate."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def potential(x, k):
    a, b, c, d = x
    if a + b < c + d:
        a, b, c, d = c, d, a, b
    u = (Q(3, 2) * k * k + Q(-a * a + c * c + b * b + d * d, 4)
         - Q(a * b + a * c + a * d + b * c + c * d, 2)
         + Q(b * d, 2))
    if a < c:
        u += (a - c) * (c - b + d)
    elif b < d:
        u += Q((b - d) ** 2, 2)
    return u


def allowed(x, k):
    a, b, c, d = x
    return (all(0 <= v <= k for v in x)
            and b <= a and d <= c and d <= a and b <= c + 1)


def shifted(x):
    a, b, c, d = x
    return a, b, c + 1, d


def shell(values, gap):
    values = values[:]
    moves = 0
    for i in range(gap, len(values)):
        key = values[i]
        j = i
        while j >= gap and values[j - gap] > key:
            values[j] = values[j - gap]
            moves += 1
            j -= gap
        values[j] = key
    return values, moves


def literal_extension(k, rng):
    n = 4 * k
    indeg = [0] * n
    succ = [[] for _ in range(n)]
    for gap in (2 * k, 2 * k + 1):
        for i in range(n - gap):
            succ[i].append(i + gap)
            indeg[i + gap] += 1
    avail = [i for i in range(n) if indeg[i] == 0]
    values = [-1] * n
    rank = 0
    while avail:
        pos = avail.pop(rng.randrange(len(avail)))
        values[pos] = rank
        rank += 1
        for child in succ[pos]:
            indeg[child] -= 1
            if indeg[child] == 0:
                avail.append(child)
    return values


def verify_actual(values, k):
    n = 4 * k
    assert all(values[i] < values[i + g] for g in (2 * k, 2 * k + 1)
               for i in range(n - g))
    cross = sum(values[i] < values[j]
                for i in range(2 * k, n) for j in range(i % 2, 2 * k, 2))
    post, reward = shell(values, 2)
    _, terminal = shell(post, 1)
    assert reward <= 2 * k * (k - 1) + cross
    assert terminal + cross <= Q(3, 2) * k * k + 3 * k - 1
    assert reward + terminal <= Q(7, 2) * k * k + k - 1
    rank_order = sorted(range(n), key=values.__getitem__)
    counts = [0] * 4
    integral = Q(0)
    selected_cross = 0
    for token in rank_order:
        category = (0 if token < 2 * k else 1) + 2 * (token % 2)
        old = counts[:]
        if category == 0:
            selected_cross += counts[1]
        elif category == 2:
            selected_cross += counts[3]
        counts[category] += 1
        assert allowed(counts, k)
        l = old[0] + old[1] - old[2] - old[3] - 1
        r = counts[0] + counts[1] - counts[2] - counts[3] - 1
        integral += Q(abs(l) + abs(r), 4)
    assert cross == selected_cross
    assert integral + cross <= Q(3, 2) * k * k + 2 * k
    assert terminal <= integral + k - 1


def main():
    edges = 0
    for k in range(1, 13):
        assert potential((0, 0, 1, 0), k) == Q(3, 2) * k * k - Q(1, 4)
        assert potential((k, k, k + 1, k), k) == -2 * k - Q(1, 4)
        for x in product(range(k + 1), repeat=4):
            if not allowed(x, k):
                continue
            for j in range(4):
                y = list(x)
                y[j] += 1
                if not allowed(y, k):
                    continue
                l = x[0] + x[1] - x[2] - x[3] - 1
                r = y[0] + y[1] - y[2] - y[3] - 1
                gain = x[1] if j == 0 else x[3] if j == 2 else 0
                assert potential(shifted(x), k) - potential(shifted(y), k) >= (
                    Q(abs(l) + abs(r), 4) + gain)
                edges += 1
    print(f"passed {edges} exact rational edges of the literal four-count relaxation")
    rng = Random(610154)
    assignments = full_inputs = 0
    for k in range(2, 65):
        for _ in range(20):
            verify_actual(literal_extension(k, rng), k)
            assignments += 1
        word = (list(range(2 * k - 1, 0, -2))
                + [v for a in range(k - 1, -1, -1) for v in (2 * a, 2 * k + 2 * a + 1)]
                + list(range(4 * k - 2, 2 * k - 1, -2)))
        values = [-1] * (4 * k)
        for rank, pos in enumerate(word):
            values[pos] = rank
        verify_actual(values, k)
        post, r = shell(values, 2)
        _, s = shell(post, 1)
        assert r + s == (7 * k * k - 3 * k) // 2
        assignments += 1
        for _ in range(10):
            values = list(range(4 * k))
            rng.shuffle(values)
            total = prefix = 0
            for gap in (2 * k + 1, 2 * k, 2, 1):
                values, moves = shell(values, gap)
                total += moves
                if gap > 2:
                    prefix += moves
            assert prefix <= 4 * k - 1
            assert total <= Q(7, 2) * k * k + 5 * k - 2
            assert values == list(range(4 * k))
            full_inputs += 1
    print(f"passed {assignments} literal fixed-image assignments and witnesses; "
          f"{full_inputs} arbitrary full four-pass inputs")


if __name__ == "__main__":
    main()
