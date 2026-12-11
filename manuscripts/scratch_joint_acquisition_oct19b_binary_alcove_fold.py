"""Fresh finite binary alcove / marked q=2 identity check.

No frozen verifier imports, registration, or asymptotic inference.
"""
from math import gcd
from random import Random


def gap_sort(a, g):
    a = list(a)
    w = 0
    for i in range(g, len(a)):
        j = i
        while j >= g and a[j-g] > a[j]:
            a[j-g], a[j] = a[j], a[j-g]
            w += 1
            j -= g
    return a, w


def canonical_binary(q, g, counts):
    """First high positions; binary LOW is a prefix in every q rail."""
    assert gcd(q, g) == 1
    order = [j*g % q for j in range(q)]
    y = [a + q*counts[a] - j*g for j, a in enumerate(order)]
    period = q*g
    reps = sorted(v % period for v in y)
    quotient, rem = divmod((sum(y)-sum(reps))//period, q)
    asc = reps[rem:] + [v+period for v in reps[:rem]]
    desc = [v+quotient*period for v in asc][::-1]
    out = [None]*q
    for j, a in enumerate(order):
        boundary = desc[j]+j*g
        assert (boundary-a) % q == 0
        out[a] = (boundary-a)//q
    assert min(out) >= 0 and sum(out) == sum(counts)
    return out


def fold2(h, g):
    assert g % 2
    d = g//2
    return d+1-abs((h+d) % (2*g)-g)


def marked2(a, g):
    """Exact insertion moves from the one ORIGINAL numeric rank path."""
    d = g//2
    h = 0
    w = 0
    for _, site in sorted((v, i) for i, v in enumerate(a)):
        if site % 2 == 0:
            h += 1
            w += max(0, (d+1-h)//g)
        else:
            h -= 1
            w += max(0, (h+d)//g)
    return w


def marked_q(a, q, g):
    assert gcd(q, g) == 1
    order = [j*g % q for j in range(q)]
    inverse_order = {a:j for j, a in enumerate(order)}
    counts = [0]*q
    w = 0
    for _, site in sorted((v, i) for i, v in enumerate(a)):
        rail = site % q
        counts[rail] += 1
        j = inverse_order[rail]
        u = [(rail+q*counts[rail]-k*g)//q
             for k, rail in enumerate(order)]
        w += sum(max(0, 1+(u[k]-u[j])//g) for k in range(j+1, q))
        w += sum(max(0, (u[k]-u[j])//g) for k in range(j))
    return w


def check():
    rng = Random(19102489)
    binary = 0
    marked = 0
    general_marked = 0
    for q in range(2, 15):
        for g in range(1, 19):
            if gcd(q, g) != 1:
                continue
            for _ in range(7):
                counts = [rng.randrange(13) for _ in range(q)]
                n = max(1, max(a+q*c for a, c in enumerate(counts))+g)
                a = [0 if i//q < counts[i % q] else 1 for i in range(n)]
                b, _ = gap_sort(a, g)
                out = [sum(v == 0 for v in b[r::q]) for r in range(q)]
                assert out == canonical_binary(q, g, counts), (q, g, counts, out)
                binary += 1
    for n in (8, 16, 25, 48):
        for _ in range(25):
            a = list(range(n))
            rng.shuffle(a)
            a[::2] = sorted(a[::2])
            a[1::2] = sorted(a[1::2])
            for g in range(1, n, 2):
                b, w = gap_sort(a, g)
                assert w == marked2(a, g), (n, g, a, w, marked2(a, g))
                before = after = 0
                pa = {v:i for i, v in enumerate(a)}
                pb = {v:i for i, v in enumerate(b)}
                for v in range(n):
                    before += 1 if pa[v] % 2 == 0 else -1
                    after += 1 if pb[v] % 2 == 0 else -1
                    assert after == fold2(before, g), (n, g, v, before, after)
                marked += 1
    for q in range(2, 12):
        for g in range(1, 16):
            if gcd(q, g) != 1:
                continue
            for _ in range(3):
                n = 2*q+17
                a = list(range(n))
                rng.shuffle(a)
                for r in range(q):
                    a[r::q] = sorted(a[r::q])
                _, w = gap_sort(a, g)
                assert w == marked_q(a, q, g), (q, g, a, w, marked_q(a, q, g))
                general_marked += 1
    print(dict(binary_passes=binary, ordinary_marked_passes=marked,
               general_rail_marked_passes=general_marked,
               scope='exact finite same-input identities only'))


if __name__ == '__main__':
    check()
