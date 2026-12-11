"""New jointly acquired CRT rounded strips, exact retained Apéry only.

This explores genuinely shared digit progress; it does not use actual
numeric means or assert an asymptotic upper from finite instances.
"""
from math import prod, log2


def anchors(p):
    out = []
    a = p
    while a > 1:
        a = (a+2)//3
        a += not (a % 2)
        out.append(a)
    return out


def build(primes, order):
    q = prod(primes)
    R = q+1
    H = 1
    while H < (max(primes)-1)*(R-1):
        H *= 2
    w = [r*R for r in range(q)]
    word = []
    def add(g):
        nonlocal w
        if g >= w[g % q]:
            return
        assert 2*g >= w[2*g % q] and 3*g >= w[3*g % q]
        old = w
        w = [min(old[r], g+old[(r-g) % q]) for r in range(q)]
        word.append(g)
    h = H//2
    while h:
        if order == 0:
            for p in primes:
                for a in anchors(p):
                    add(h*(q//p)*a)
        else:
            rows = [anchors(p) for p in primes]
            for t in range(max(map(len, rows))):
                for p, row in zip(primes, rows):
                    if t < len(row):
                        add(h*(q//p)*row[t])
        h //= 2
    assert all(g >= w[g % q] for g in (q//p for p in primes))
    return q, max(w)-q+1, word


if __name__ == '__main__':
    for ps in ((3,), (3,5), (3,5,7), (3,5,7,11), (3,5,7,11,13)):
        for order in (0,1):
            q, c, word = build(ps, order)
            print(dict(primes=ps, q=q, order=order, passes=len(word),
                       conductor=c, paid_over_logsq=len(word)/log2(q)**2), flush=True)
