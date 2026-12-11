"""Exact global numeric-key inversion-degree entropy exchange identities.

New pure calibration; does not run registered verifiers or alter audits.
Integer products check the potentially growing redistribution exactly.
"""
from itertools import permutations
from random import Random
from math import log
import json


def degrees(a):
    out = [0] * len(a)
    for i in range(len(a)):
        for j in range(i+1, len(a)):
            if a[i] > a[j]:
                out[a[i]] += 1
                out[a[j]] += 1
    return out


def check(a, i, j):
    hi, lo = a[i], a[j]
    assert hi > lo
    ds = degrees(a)
    inner = a[i+1:j]
    low = sum(x < lo for x in inner)
    high = sum(x > hi for x in inner)
    middle = [x for x in inner if lo < x < hi]
    k = len(middle)
    p = sum(lo < x < hi for x in a[:i])
    q = sum(lo < x < hi for x in a[j+1:])
    shared = ds[hi] - low - k - 1 - q
    assert shared >= 0
    assert ds[lo] == shared + high + k + 1 + p
    b = list(a)
    b[i], b[j] = b[j], b[i]
    dt = degrees(b)
    assert dt[hi] == shared + high + q
    assert dt[lo] == shared + low + p
    for x in range(len(a)):
        if x not in (hi,lo):
            assert dt[x] == ds[x] - (2 if x in middle else 0)
    # Remove k+1 from each endpoint; then transfer its low/high load.
    initial_product = (ds[hi]+1) * (ds[lo]+1)
    reduced_product = (ds[hi]-k) * (ds[lo]-k)
    final_product = (dt[hi]+1) * (dt[lo]+1)
    assert final_product <= (1+p+q) * reduced_product
    exact_drop = (log(initial_product/final_product)
                  + sum(log((ds[x]+1)/(ds[x]-1)) for x in middle))
    payment = ((k+1)*(1/(ds[hi]+1)+1/(ds[lo]+1))
               + sum(log((ds[x]+1)/(ds[x]-1)) for x in middle))
    assert exact_drop + 1e-10 >= payment - log(1+p+q)
    return len(middle), p+q


if __name__ == '__main__':
    count = 0
    for n in range(2,7):
        for a in permutations(range(n)):
            for i in range(n):
                for j in range(i+1,n):
                    if a[i] > a[j]:
                        check(a,i,j)
                        count += 1
    rng = Random(1910202631)
    for n in (10,20,40):
        for _ in range(100):
            a = rng.sample(range(n),n)
            i,j = sorted(rng.sample(range(n),2))
            if a[i] < a[j]:
                a[i],a[j] = a[j],a[i]
            check(a,i,j)
            count += 1
    print(json.dumps(dict(actual_inverted_exchanges=count,
                          endpoint_and_middle_degrees='PASS',
                          integer_entropy_product_bound='PASS')))
