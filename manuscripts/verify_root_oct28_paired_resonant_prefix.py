"""Actual held-prefix source for a costly pair, including finite ranks."""
from decimal import Decimal, localcontext
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json


def first_odd_multiple(lo, d):
    k = (lo+d-1)//d
    if k % 2 == 0:
        k += 1
    return d*k


def candidate_counts(h, K, d):
    hi = h+h//K
    M = hi//2-h//2
    def below(x):
        return (x+d-1)//(2*d)
    return hi, M, below(hi)-below(h)


def source(n, d, c):
    inverse = pow(-2, -1, d)
    raw = [i-c*(inverse*i % d)+c*(d-1)//2 for i in range(n)]
    order = sorted(range(n), key=raw.__getitem__)
    assert all(raw[order[i]] < raw[order[i+1]] for i in range(n-1))
    ranks = [0]*n
    for rank, pos in enumerate(order):
        ranks[pos] = rank
    return raw, ranks


def run(a, word):
    a = list(a)
    W = C = B = 0
    for g in word:
        for i in range(g, len(a)):
            B += 1
            key, j = a[i], i
            while j >= g:
                C += 1
                if a[j-g] <= key:
                    break
                a[j] = a[j-g]
                j -= g
                W += 1
            a[j] = key
    return a, (W, C, B)


def main():
    audit = dict(real_originals=0, held_complete_passes=0,
                 target_passes=0, full_sorting_histories=0,
                 exact_event_products=0, off_subsequence_calendars=0,
                 production_prefix_blocks=0)
    examples = []
    for d in [3, 5, 9]:
        K, H = 4, 16
        n = 1024*K*d*d
        h = (n-1)//2
        prefix = []
        probability = Fraction(1)
        while h > 32*K*d:
            hi, M, D = candidate_counts(h, K, d)
            assert 2*d*D >= M
            q = first_odd_multiple(h, d)
            assert q < hi
            prefix += [q, q-2]
            probability *= Fraction(D, M)
            h = K*h//(K+1)-2
        assert h > 16*K*d and h >= H
        hi, M, _ = candidate_counts(h, K, d)
        c = first_odd_multiple(h, d)
        assert c < hi and M <= 17*d
        probability /= M
        r = len(prefix)//2+1
        assert probability >= Fraction(1, (17*d)**r)
        assert n >= 4*d*(c-2) and c > 2*d
        raw, x = source(n, d, c)
        y, paid = run(x, prefix+[c])
        assert y == x and paid[0] == 0 and paid[1] == paid[2]
        audit['held_complete_passes'] += len(prefix)+1
        z, target = run(y, [c-2])
        assert target[0]*8 >= n*d
        # Independent entry inversion count from the actual initial phases.
        inverse = pow(-2, -1, d)
        direct = sum(1 for k in range(1, d)
                     for i in range(n-k*(c-2))
                     if (inverse*i % d)+k < d)
        assert direct == target[0]
        audit['real_originals'] += 1
        audit['target_passes'] += 1
        audit['exact_event_products'] += 1
        full = None
        if d == 3:
            tail = []
            hn = K*h//(K+1)-2
            while hn >= H:
                q = hn if hn % 2 else hn+1
                assert q < hn+hn//K
                tail += [q, q-2]
                hn = K*hn//(K+1)-2
            tail.append(1)
            done, rest = run(z, tail)
            assert done == list(range(n))
            full = tuple(paid[i]+target[i]+rest[i] for i in range(3))
            assert all(a > b for a, b in zip(prefix+[c,c-2]+tail, (prefix+[c,c-2]+tail)[1:]))
            audit['full_sorting_histories'] += 1
        examples.append(dict(n=n, d=d, target_anchor=c, event_blocks=r,
                             moment_order=2*r, prefix_W_C_scans=paid,
                             target_W_C_scans=target,
                             full_W_C_scans=full))
    # Exercise the all-N rounding, including odd lengths between square
    # thresholds; these are arithmetic checks, not additional array runs.
    for K in [4, 8, 16]:
        for d in range(3, 34, 2):
            base = 1024*K*d*d
            for n in [base+1, base+17*d, 1024*K*(d+2)**2-1]:
                chosen = isqrt(n//(1024*K))
                if chosen % 2 == 0:
                    chosen -= 1
                assert chosen == d and 1024*K*d*d <= n < 4096*K*d*d
                h = (n-1)//2
                while h > 32*K*d:
                    _, M, D = candidate_counts(h, K, d)
                    assert 2*d*D >= M
                    h = K*h//(K+1)-2
                hi, M, _ = candidate_counts(h, K, d)
                c = first_odd_multiple(h, d)
                assert 16*K*d < h <= 32*K*d and c < hi
                assert M <= 17*d and n >= 4*d*(c-2)
                audit['off_subsequence_calendars'] += 1
    # True production constants; compute the exact target checkpoint, but
    # do not allocate its astronomical physical input.
    K, H = 1 << 16, 1 << 272
    d = H+1
    n = 1024*K*d*d
    selected = isqrt(n//(1024*K))
    if selected % 2 == 0:
        selected -= 1
    assert selected == d
    h = (n-1)//2
    t = 0
    while h > 32*K*d:
        hi, M, D = candidate_counts(h, K, d)
        assert M >= 4*d and 2*d*D >= M
        h = K*h//(K+1)-2
        t += 1
    hi, M, D = candidate_counts(h, K, d)
    c = first_odd_multiple(h, d)
    assert 16*K*d < h <= 32*K*d and h >= H
    assert c < hi and M <= 17*d and n >= 4*d*(c-2)
    with localcontext() as ctx:
        ctx.prec = 80
        bound = Decimal(64*d).ln()/(Decimal(K+1)/K).ln()+2
        assert t+1 <= bound
    audit['production_prefix_blocks'] = t
    result = dict(status='PASS', counts=audit, examples=examples,
                  production=dict(N_bits=n.bit_length(), D_bits=d.bit_length(),
                                  target_block=t+1, moment_order=2*(t+1)),
                  scope='one fixed original and a positive-probability prefix event; not every support word is costly')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
