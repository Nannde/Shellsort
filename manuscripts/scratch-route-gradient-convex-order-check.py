"""Independent ordinary-input checks; no imports and no audit-file writes."""
from itertools import permutations


def gap_sort(x, g):
    y = list(x)
    moves = 0
    for j in range(g, len(y)):
        key = y[j]
        i = j
        while i >= g and y[i-g] > key:
            y[i] = y[i-g]
            i -= g
            moves += 1
        y[i] = key
    return tuple(y), moves


def gradient(v, a):
    n = len(v)
    return tuple(v[i] - v[(i+a) % n] for i in range(n))


def hinge(d, strike):
    return sum(max(z-strike, 0) for z in d)


def check(x, g):
    n = len(x)
    y, W = gap_sort(x, g)
    v = tuple(x[i]-i for i in range(n))
    vnew = tuple(y[i]-i for i in range(n))
    for a in range(n):
        old = sorted(gradient(v, a), reverse=True)
        new = sorted(gradient(vnew, a), reverse=True)
        before = after = 0
        for b, c in zip(old, new):
            before += b
            after += c
            assert after <= before, (x, g, a, old, new)
        assert before == after == 0
    occupation = signed_a = signed_b = 0
    for a in range(g, n, g):
        d = gradient(v, a)
        e = gradient(vnew, a)
        I = sum(z > a for z in d)
        occupation += I
        assert I == hinge(d, a)-hinge(d, a+1)
        assert I == hinge(d, a-1)-hinge(d, a)
        assert hinge(e, a-1) == hinge(e, a) == hinge(e, a+1) == 0
        signed_a += (hinge(d, a)-hinge(e, a)) - (hinge(d, a+1)-hinge(e, a+1))
        signed_b += (hinge(d, a-1)-hinge(e, a-1)) - (hinge(d, a)-hinge(e, a))
    assert W == occupation == signed_a == signed_b


if __name__ == '__main__':
    histories = 0
    for n in range(2, 8):
        for x in permutations(range(n)):
            for g in range(1, n):
                check(x, g)
                histories += 1
        print(dict(n=n, histories=histories), flush=True)
    print(dict(status='PASS', histories=histories,
               scope='finite ordinary illustration; all-N proof is in the note'))
