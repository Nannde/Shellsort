"""Diagnostic only: actual cross-order entries and a proposed scaled stock.

No universal inequality is inferred from this search.
"""
from pathlib import Path
from random import Random
import json


def source(n, a, b, rng, mode):
    degree = [int(i >= a)+int(i >= b) for i in range(n)]
    ready = list(range(min(a, n)))
    x = [0]*n
    for rank in range(n):
        if mode == 0:
            at = max(range(len(ready)), key=ready.__getitem__)
        elif mode == 1:
            at = min(range(len(ready)), key=ready.__getitem__)
        elif mode == 2:
            at = rng.randrange(len(ready))
        else:
            period = mode
            at = max(range(len(ready)), key=lambda j: (ready[j] % period, ready[j]))
        i = ready.pop(at)
        x[i] = rank
        for d in (a, b):
            j = i+d
            if j < n:
                degree[j] -= 1
                if degree[j] == 0:
                    ready.append(j)
    return x


def M(x):
    return sum(max(0, a-b) for a,b in zip(x, x[1:]))


def fee(x, g):
    y = x[:]
    w = 0
    for i in range(g, len(y)):
        key,j = y[i],i
        while j >= g and y[j-g] > key:
            y[j] = y[j-g]
            j -= g
            w += 1
        y[j] = key
    return w, M(x)-M(y)


def main():
    rng = Random(27102813)
    cases = 0
    best = None
    for g in (3,4,5,8,9,16,17,32,33):
        for n in (3*g+7, 10*g+1, 3*g*g+5):
            for mode in [0,1]+[2]*20+list(range(3,min(2*g,45))):
                x = source(n,g-1,g+1,rng,mode)
                assert all(x[i] < x[i+d] for d in (g-1,g+1) for i in range(n-d))
                w,drop = fee(x,g)
                assert drop >= w
                den = n*(g-1)+drop
                record = dict(n=n,g=g,q=1,mode=mode,moves=w,stock_drop=drop,
                              score_numerator=w*(g-1),score_denominator=den,
                              entry=x)
                if best is None or record['score_numerator']*best['score_denominator'] > best['score_numerator']*den:
                    best = record
                cases += 1
    result = dict(scope='Finite common-history diagnostic; scaled GS inequality remains unproved.',
                  cases=cases,best=best)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(dict(cases=cases,best={k:v for k,v in best.items() if k!='entry'})))


if __name__ == '__main__':
    main()
