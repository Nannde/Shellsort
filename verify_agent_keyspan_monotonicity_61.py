"""Independent fixed-lag/key-span monotonicity and fine-pass payment diagnostics."""
import itertools
import json
import random
from pathlib import Path


def gap_sort(a, q):
    b = list(a)
    for r in range(min(q, len(a))):
        b[r::q] = sorted(a[r::q])
    return b


def lag_span(a, lag):
    return sum(max(x - y, 0) for x, y in zip(a, a[lag:]))


def potential(a, d):
    return sum(lag_span(a, lag) for lag in range(d, len(a), d))


def long_span(a, q):
    return sum(lag_span(a, lag) for lag in range(3*q, len(a), q))


def sorted_at(a, g):
    return all(x <= y for x, y in zip(a, a[g:]))


def filters(n, p, h):
    a = [0]*n
    def rec(i):
        if i == n:
            yield a[:]
            return
        forced = (i >= p and a[i-p]) or (i >= h and a[i-h])
        for bit in (1,) if forced else (0, 1):
            a[i] = bit
            yield from rec(i+1)
    yield from rec(0)


def binary_contraction_identity(a, q, lag):
    # One common window includes every disagreement of b and b(.+lag).
    # A few extra q steps make its padding checks transparent.
    def bit(i):
        return 0 if i < 0 else 1 if i >= len(a) else a[i]
    plus = [0]*q
    minus = [0]*q
    for i in range(-lag-q, len(a)+q):
        x, y = bit(i), bit(i+lag)
        plus[i % q] += x*(1-y)
        minus[i % q] += (1-x)*y
    b = gap_sort(a, q)
    drop = lag_span(a, lag)-lag_span(b, lag)
    assert drop == sum(min(x,y) for x,y in zip(plus, minus))


def main():
    rng = random.Random(611011)
    exhaustive = 0
    for n in range(1, 10):
        for a in itertools.product((0,1), repeat=n):
            for q in range(1,n+1):
                b = gap_sort(a,q)
                for lag in range(1,n):
                    assert lag_span(b,lag) <= lag_span(a,lag)
                    binary_contraction_identity(a,q,lag)
                exhaustive += 1
    numeric = 0
    for n in (6,8,10,20,40):
        for _ in range(1000):
            a = [rng.randrange(-10,11) for _ in range(n)]
            q = rng.randrange(1,n+1)
            b = gap_sort(a,q)
            assert all(lag_span(b,lag) <= lag_span(a,lag) for lag in range(1,n))
            for d in range(1,n+1):
                assert potential(b,d) <= potential(a,d)
            numeric += 1
    rows = []
    for d,q,p,h,n in ((4,5,9,7,17),(4,5,9,7,20),(4,9,13,11,29),
                       (2,5,7,3,17)):
        assert p%d == q%d == 1 and h%d == 3%d
        assert 3*q-h >= 2*(p-q)
        count = positive = 0
        best = None
        for a in filters(n,p,h):
            count += 1
            b = gap_sort(a,q)
            drop = potential(a,d)-potential(b,d)
            long = long_span(a,q)
            assert drop >= 0
            if long:
                positive += 1
                if best is None or drop*best['long'] < best['drop']*long:
                    best = dict(drop=drop,long=long,input=a,output=b)
        rows.append(dict(d=d,q=q,p=p,h=h,n=n,filters=count,
                         long_positive=positive,minimum=best))
    out = dict(all_checks_passed=True,exhaustive_binary_passes=exhaustive,
               random_numeric_passes=numeric,fine_binary_payment_diagnostics=rows,
               scope='Finite diagnostics; monotonicity is proved in companion note; payment minima do not prove a general inequality.')
    path = Path('scratch-agent-keyspan-monotonicity-audit-61.json')
    path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out,indent=2))


if __name__ == '__main__':
    main()
