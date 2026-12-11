"""Exact q-runner threshold folds and gross rank-edge costs.

Research implementation, not an asymptotic upper bound. The cyclic sorted
lift is the standard affine-alcove/abacus operation; no novelty is asserted
for that operation. All comparisons are ordinary complete insertion sorts.
No old verifier or frozen module is imported.
"""
from __future__ import annotations

import itertools
import math
import random


def coprime_fold(a: tuple[int, ...], g: int) -> tuple[int, ...]:
    q = len(a)
    assert math.gcd(q, g) == 1
    order = [(j*g) % q for j in range(q)]
    y = [a[r] - (j*g)//q for j, r in enumerate(order)]
    # z=-y must be sorted ascending in an interval of length g, with its
    # original residue multiset modulo g and its original sum.
    rem = sorted((-v) % g for v in y)
    turns, residual = divmod(-sum(y)-sum(rem), g)
    assert residual == 0
    base, rotation = divmod(turns, q)
    lift = rem[rotation:] + [v+g for v in rem[:rotation]]
    lift = [v+base*g for v in lift]
    out = [0]*q
    for j, r in enumerate(order):
        out[r] = -lift[j] + (j*g)//q
    assert sum(out) == sum(a)
    return tuple(out)


def fold(a: tuple[int, ...], g: int) -> tuple[int, ...]:
    q = len(a)
    d = math.gcd(q, g)
    out = list(a)
    for r in range(d):
        sub = tuple(a[s] for s in range(r, q, d))
        image = coprime_fold(sub, g//d)
        for s, v in zip(range(r, q, d), image):
            out[s] = v
    return tuple(out)


def edge_fee(a: tuple[int, ...], r: int, g: int) -> int:
    """g-chain inversions of the next-largest key on old q-runner r."""
    q = len(a)
    p = r+q*a[r]
    d = math.gcd(q, g)
    reduced = g//d
    inverse = pow(q//d, -1, reduced) if reduced > 1 else 0
    bill = 0
    for s, count in enumerate(a):
        if (p-s) % d:
            continue
        lo, hi = max(0, (p-s)//q+1), count-1
        residue = (((p-s)//d)*inverse) % reduced
        first = lo+(residue-lo) % reduced
        if first <= hi:
            bill += (hi-first)//reduced+1
    return bill


def literal(a, g):
    x = list(a)
    moves = 0
    for i in range(g, len(x)):
        v, j = x[i], i
        while j >= g and x[j-g] > v:
            x[j] = x[j-g]
            j -= g
            moves += 1
        x[j] = v
    return x, moves


def rank_path_bill(x, q, word):
    assert all(x[i] < x[i+q] for i in range(len(x)-q))
    initial = [0]*q
    total = 0
    for p in sorted(range(len(x)), key=lambda i: x[i]):
        a = tuple(initial)
        r = p % q
        for g in word:
            total += edge_fee(a, r, g)
            b = list(a); b[r] += 1
            image_a, image_b = fold(a, g), fold(tuple(b), g)
            diff = [v-u for u, v in zip(image_a, image_b)]
            assert diff.count(1) == 1 and diff.count(0) == q-1, (a, r, g, diff)
            r = diff.index(1)
            a = image_a
        initial[p % q] += 1
    return total


def literal_path(x, word):
    total = 0
    for g in word:
        x, w = literal(x, g)
        total += w
    return x, total


def diagnostics():
    binary_checks = ordinary_checks = 0
    rng = random.Random(241024)
    for q in range(2, 9):
        for n in range(q, 5*q+1):
            caps = tuple(len(range(r, n, q)) for r in range(q))
            for _ in range(12):
                a = tuple(rng.randrange(c+1) for c in caps)
                x = [int(i//q >= a[i % q]) for i in range(n)]
                for g in range(1, n+2):
                    y, _ = literal(x, g)
                    image = tuple(sum(y[i] == 0 for i in range(r, n, q)) for r in range(q))
                    assert fold(a, g) == image, (q, n, g, a, image, fold(a,g))
                    binary_checks += 1
    for q in range(2, 8):
        for n in range(q, 8*q+1):
            for _ in range(5):
                x = list(range(n)); rng.shuffle(x)
                for r in range(q):
                    x[r::q] = sorted(x[r::q])
                # Include rises, repetitions, non-coprime and vacuous gaps.
                word = tuple(rng.randrange(1, n+3) for _ in range(8))+(1,)
                y, actual = literal_path(x, word)
                assert y == list(range(n))
                predicted = rank_path_bill(x, q, word)
                assert actual == predicted, (q,n,word,actual,predicted)
                ordinary_checks += 1
    return {"binary_complete_pass_checks": binary_checks,
            "ordinary_wholeword_checks": ordinary_checks}


if __name__ == "__main__":
    print(diagnostics(), flush=True)
