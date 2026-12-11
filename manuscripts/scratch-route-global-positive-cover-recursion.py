"""Paid sparse node constructed from certified low-Apéry translate covers.

Every chosen word is genuine and computable. No asymptotic conductor bound.
The bounded greedy cover oracle is only a sufficient certificate, not optimal.
"""
from math import ceil, log2, log


def cover(a, t, budget):
    e = len(a)
    full = (1 << e)-1
    mask = sum(1 << r for r, value in enumerate(a) if value <= t)
    remaining = full
    shifts = []
    for _ in range(budget):
        score, chosen, hit = 0, None, None
        for u in range(e):
            rotated = ((mask << u) | (mask >> (e-u))) & full
            amount = (remaining & rotated).bit_count()
            if amount > score:
                score, chosen, hit = amount, u, rotated
        if not score:
            return None
        shifts.append(chosen)
        remaining &= ~hit
        if not remaining:
            return shifts
    return None


def build(d, R, budget):
    if d == 1:
        return dict(word=[], apery=[0], conductor=0, phases=[])
    child = build(d//2, R, budget)
    w = [r*R for r in range(d)]
    word = []

    def held(g):
        return g >= w[g % d]

    def add(g):
        nonlocal w
        if held(g):
            return
        assert held(2*g) and held(3*g)
        old = w
        w = [min(old[r], g+old[(r-g) % d]) for r in range(d)]
        word.append(g)

    for g in child['word']:
        add(2*g)
    if d == 2:
        for _ in range(budget):
            g = max(1, (w[1]+2)//3)
            g += not(g % 2)
            add(g)
        return dict(word=word, apery=w, conductor=max(w)-d+1,
                    phases=[dict(d=d, t=0, childC=0, count=len(word))])
    a, C = child['apery'], child['conductor']
    low, high = -1, max(a)
    chosen = [0]
    # Every accepted upper endpoint carries its own exact cover certificate.
    # Greedy success need not be monotone; no optimality is claimed here.
    while high-low > 1:
        middle = (high+low)//2
        candidate = cover(a, middle, budget)
        if candidate is None:
            low = middle
        else:
            high, chosen = middle, candidate
    t = high
    assert set((u+s) % (d//2) for u in chosen
               for s, value in enumerate(a) if value <= t) == set(range(d//2))
    K = max(C, (2*C+R+2)//3)
    start = len(word)
    for u in chosen:
        g = 2*u+1
        g += d*max(0, (K-g+d-1)//d)
        assert K <= g < K+d
        add(g)
    c = max(w)-d+1
    assert c <= R+K+2*t
    return dict(word=word, apery=w, conductor=c,
                phases=child['phases']+[dict(d=d, t=t, childC=C,
                                            count=len(word)-start)])


if __name__ == '__main__':
    import sys
    maxJ = int(sys.argv[1]) if len(sys.argv)>1 else 12
    for A in (1, 2, 4):
        for J in range(4, maxJ+1):
            q = 2**J
            k = ceil(A*J/log2(J+2))
            result = build(q, q+1, k)
            p = result['phases'][-1]
            print(dict(A=A, J=J, k=k, passes=len(result['word']),
                       c=result['conductor'],
                       exponent=round(log(max(1, result['conductor']), q), 6),
                       t=p['t'], childC=p['childC'],
                       relative_t=round(p['t']/max(1, p['childC']), 5)), flush=True)
