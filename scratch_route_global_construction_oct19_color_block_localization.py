"""Fresh literal checks for CB1--CB4, independent of frozen verifiers."""
import itertools
import random


def run(x, word):
    x = list(x)
    swaps = []
    for g in word:
        for i in range(g, len(x)):
            j = i
            while j >= g and x[j-g] > x[j]:
                swaps.append((x[j-g], x[j]))
                x[j-g], x[j] = x[j], x[j-g]
                j -= g
    return x, swaps


def repair(x, m, shift, H):
    n = len(x)
    groups = {}
    for i, a in enumerate(x):
        bi, ba = (i-shift)//m, (a-shift)//m
        if bi != ba:
            assert abs(bi-ba) == 1
            boundary = shift + max(bi, ba)*m
            assert boundary-H <= i < boundary+H
            assert boundary-H <= a < boundary+H
            groups.setdefault(boundary, []).append(i)
    y = list(x)
    for boundary, sites in groups.items():
        for i, a in zip(sorted(sites), sorted(x[i] for i in sites)):
            y[i] = a
    assert all((i-shift)//m == (a-shift)//m for i, a in enumerate(y))
    boundaries = list(range(shift, n+H+m, m)) + list(range(shift-m, -H-m, -m))
    def color(a):
        for b in boundaries:
            if b-H <= a < b+H:
                return ("band", b)
        return ("single", a)
    assert all(color(a) == color(b) for a, b in zip(x, y))
    return y, color


def check(x, m, word):
    H = max((abs(i-a) for i, a in enumerate(x)), default=0)
    assert m > 2*H
    output, sx = run(x, word)
    pooled = 0
    for shift in range(m):
        y, color = repair(x, m, shift, H)
        _, sy = run(y, word)
        ux = sum(color(a) == color(b) for a, b in sx)
        uy = sum(color(a) == color(b) for a, b in sy)
        assert len(sx)-len(sy) == ux-uy
        pooled += ux
    exact = sum(max(2*H-abs(a-b), 0) for a, b in sx)
    assert pooled == exact
    return m, len(sx)


def soft_reference(x, H):
    n = len(x)
    pos = [0]*n
    for i, a in enumerate(x):
        pos[a] = i
    bad = {a for a in range(n) if abs(pos[a]-a) > H}
    y = [None]*n
    for a in bad:
        y[a] = a
    good = iter(a for a in x if a not in bad)
    for i in range(n):
        if y[i] is None:
            y[i] = next(good)
    assert max((abs(i-a) for i, a in enumerate(y)), default=0) <= 2*H
    py = [0]*n
    for i, a in enumerate(y):
        py[a] = i
    weighted = 0
    for a in range(n):
        for b in range(a):
            if (pos[a] < pos[b]) != (py[a] < py[b]):
                assert a in bad or b in bad
                weighted += a-b
    tail = sum((pos[a]-a)**2 for a in bad)
    assert weighted <= 16*tail
    assert sum(abs(a-b) for a, b in zip(x, y)) <= 2*weighted
    return y, tail


if __name__ == "__main__":
    rng = random.Random(20261019)
    histories = shifts = events = 0
    for n in range(2, 8):
        for x in itertools.permutations(range(n)):
            for threshold in range(1, n):
                soft_reference(x, threshold)
            H = max(abs(i-a) for i, a in enumerate(x))
            m = max(n, 2*H+1)
            word = [rng.randrange(1, m) for _ in range(6)] + [1]
            count, cost = check(x, m, word)
            histories += 1
            shifts += count
            events += cost
    for _ in range(2500):
        n = rng.randrange(8, 80)
        x = list(range(n))
        width = rng.randrange(2, 12)
        for start in range(0, n, width):
            block = x[start:start+width]
            rng.shuffle(block)
            x[start:start+width] = block
        H = max(abs(i-a) for i, a in enumerate(x))
        soft_reference(x, rng.randrange(1, 12))
        m = max(3, 2*H+1+rng.randrange(8))
        word = [rng.randrange(1, m) for _ in range(12)] + [1]
        count, cost = check(x, m, word)
        histories += 1
        shifts += count
        events += cost
    print(dict(histories=histories, shifts=shifts, actual_successes=events))
