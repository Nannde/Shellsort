"""Fresh independent literal check of BS1--BS5; writes no audits."""
from fractions import Fraction
from itertools import permutations
from random import Random


def cost(source, word):
    a = list(source)
    w = 0
    for g in word:
        for i in range(g, len(a)):
            v = a[i]
            j = i
            while j >= g and a[j - g] > v:
                a[j] = a[j - g]
                j -= g
                w += 1
            a[j] = v
    assert a == sorted(a)
    return w


def reference(x, m, shift):
    block = lambda v: (v - shift) // m
    bad = [i for i, v in enumerate(x) if block(i) != block(v)]
    keys = sorted(x[i] for i in bad)
    y = list(x)
    for i, v in zip(bad, keys):
        y[i] = v
    assert all(block(i) == block(v) for i, v in enumerate(y))
    distance = sum(abs(a - b) for a, b in zip(x, y))
    assert distance <= 2 * sum(abs(x[i] - i) for i in bad)
    return y, distance


if __name__ == "__main__":
    rng = Random(1910195531)
    seeds = []
    for m in range(2, 6):
        w = list(range(2, m))
        rng.shuffle(w)
        w += [1]
        maximum = max(cost(x, w) for x in permutations(range(m)))
        seeds.append((m, w, maximum))
    histories = shifts = 0
    for n in range(2, 8):
        for x in permutations(range(n)):
            q = sum((v - i) ** 2 for i, v in enumerate(x))
            for m, w, maximum in seeds:
                wx = cost(x, w)
                total_distance = 0
                for s in range(m):
                    y, distance = reference(x, m, s)
                    wy = cost(y, w)
                    assert abs(wx - wy) <= distance
                    assert wy <= (Fraction(n, m) + 2) * maximum
                    total_distance += distance
                    shifts += 1
                assert total_distance <= 2 * q
                assert wx <= (Fraction(n, m) + 2) * maximum + Fraction(2 * q, m)
                histories += 1
    print({"ordinary_word_histories": histories, "shifted_references": shifts,
           "exact_finite_seed_maxima": len(seeds),
           "status": "misfiled repair, shared whole-word rounding, actual boundaries PASS"})
