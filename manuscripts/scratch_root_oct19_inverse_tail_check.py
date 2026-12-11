"""Fresh verification of the inverse soft reference; no frozen output."""
from itertools import permutations
from random import Random
from fractions import Fraction
from scratch_root_oct19_retained_image_check import run, metric


def reference(x, h):
    n = len(x)
    u = [0]*n
    for i, a in enumerate(x):
        u[a] = i
    bad = {u[i] for i, a in enumerate(u) if abs(a-i) > h}
    v = [None]*n
    for a in bad:
        v[a] = a
    slots = [i for i, a in enumerate(v) if a is None]
    goods = [a for a in u if a not in bad]
    for i, a in zip(slots, goods):
        v[i] = a
    y = [0]*n
    for i, a in enumerate(v):
        y[a] = i
    assert max(abs(i-a) for i, a in enumerate(y)) <= 2*h
    tail = sum(abs(i-a) for i, a in enumerate(x) if abs(i-a) > h)
    d = metric(x, y)
    physical_inverse = sum((u.index(a)-u.index(b))*(v.index(a)-v.index(b)) < 0
                           for a in range(n) for b in range(a+1, n))
    assert d == physical_inverse
    assert d <= 8*tail
    return y, d, tail


if __name__ == '__main__':
    count = histories = 0
    for n in range(2, 9):
        for x in permutations(range(n)):
            for h in range(1, n):
                reference(x, h)
                count += 1
    rng = Random(191019241)
    for n in (17, 43, 129):
        for _ in range(80):
            x = list(range(n)); rng.shuffle(x)
            h = rng.choice((1, 2, max(1, n//5)))
            y, d, tail = reference(x, h)
            word = rng.sample(range(1, n), min(12, n-1))
            if rng.randrange(2):
                word += [1]
            wx = run(x, word)[1]
            wy = run(y, word)[1]
            assert abs(wx-wy) <= d <= 8*tail
            histories += 1
    print({'inverse_tail_references': count, 'actual_partial_or_complete_words': histories,
           'status': 'inverse metric, hard cap, linear tail price and true wholeword error PASS'})
