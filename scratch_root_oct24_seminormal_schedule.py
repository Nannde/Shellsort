"""Explore arbitrary-order parent-ready Shellsort through semigroup extensions.

Unregistered research, not a proved asymptotic bound. No frozen imports/writes.
S={0} union [N,infinity) initially. If 2g,3g are held, adjoining g changes
the truncated semigroup by S <- S union (g+S), since 2g already belongs to S.
Unlike descending Pratt, requests can go both up and down numerically.
"""
from __future__ import annotations

import argparse
import json
import math
import random


def held(bits: int, k: int, n: int) -> bool:
    return k >= n or bool((bits >> k) & 1)


def candidates(bits: int, n: int):
    for g in range(1, n):
        if not ((bits >> g) & 1) and held(bits, 2*g, n) and held(bits, 3*g, n):
            yield g


def extend(bits: int, g: int, n: int) -> int:
    assert not held(bits, g, n)
    assert held(bits, 2*g, n) and held(bits, 3*g, n)
    return (bits | (bits << g)) & ((1 << n)-1)


def pratt(n: int) -> tuple[int, ...]:
    out = set()
    a = 1
    while a < n:
        h = a
        while h < n:
            out.add(h)
            h *= 3
        a *= 2
    return tuple(sorted(out, reverse=True))


def validate(n: int, word: tuple[int, ...]) -> dict:
    # Independent ordinary coin-closure DP, not the one-shift transition.
    gens = []
    for g in word:
        reachable = [False]*n
        reachable[0] = True
        for j in range(1, n):
            reachable[j] = any(j >= h and reachable[j-h] for h in gens)
        assert 0 < g < n and not reachable[g]
        assert all(k*g >= n or reachable[k*g] for k in (2, 3))
        gens.append(g)
    assert n <= 1 or 1 in gens
    return {"n": n, "passes": len(word), "scans": sum(n-g for g in word),
            "nonmonotone_rises": sum(b > a for a, b in zip(word, word[1:]))}


def greedy(n: int, seed: int = 0, noise: float = 0.0, mode: str = "gain"):
    rng = random.Random(seed)
    bits, word = 1, []
    while not held(bits, 1, n):
        options = []
        for g in candidates(bits, n):
            new = extend(bits, g, n)
            gain = new.bit_count()-bits.bit_count()
            holes = ((1 << n)-1) ^ new
            positive = new & ~1
            first = (positive & -positive).bit_length()-1 if positive else n
            conductor = holes.bit_length()
            if mode == "gain":
                score = math.log(gain) - 0.3*math.log(n-g)
            elif mode == "conductor":
                score = math.log(gain) + 0.7*math.log(n/(conductor+1))
            elif mode == "multiplicity":
                score = math.log(gain) + 0.7*math.log(n/first)
            else:
                raise ValueError(mode)
            score += noise*rng.random()
            options.append((score, -g, g, new))
        assert options
        _, _, g, bits = max(options)
        word.append(g)
    return tuple(word)


def beam(n: int, width: int = 100, branch: int = 15):
    # Exact legal states, heuristic pruning only. A word returned is certified,
    # absence of a shorter word is NEVER claimed when states were pruned.
    mask = (1 << n)-1
    layer = {1: ()}
    for depth in range(1, len(pratt(n))+1):
        nxt = {}
        for bits, word in layer.items():
            opts = []
            for g in candidates(bits, n):
                new = extend(bits, g, n)
                gain = new.bit_count()-bits.bit_count()
                holes = mask ^ new
                first = ((new & ~1) & -(new & ~1)).bit_length()-1
                score = (new.bit_count()+0.3*gain
                         +0.1*(n-holes.bit_length())+0.1*(n-first))
                opts.append((score, g, new))
            for _, g, new in sorted(opts, reverse=True)[:branch]:
                if (new >> 1) & 1:
                    return word+(g,)
                candidate = word+(g,)
                if new not in nxt or sum(n-h for h in candidate) < sum(n-h for h in nxt[new]):
                    nxt[new] = candidate
        assert nxt
        layer = dict(sorted(nxt.items(), key=lambda kv: (
            kv[0].bit_count()+0.1*(n-(mask ^ kv[0]).bit_length()),
            -sum(n-h for h in kv[1])), reverse=True)[:width])
    return None


def literal(x, word):
    a = list(x)
    w = c = 0
    for g in word:
        moved = set()
        for i in range(g, len(a)):
            j, v = i, a[i]
            while j >= g:
                c += 1
                if a[j-g] <= v:
                    break
                # Parent-ready insertion must make one disjoint exchange.
                assert j not in moved and j-g not in moved
                moved.update((j, j-g))
                a[j] = a[j-g]
                j -= g
                w += 1
            a[j] = v
    assert a == sorted(x)
    return w, c


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--max-power", type=int, default=9)
    p.add_argument("--trials", type=int, default=12)
    p.add_argument("--beam-width", type=int, default=0)
    args = p.parse_args()
    for k in range(2, args.max_power+1):
        n = 2**k
        words = [pratt(n)] + [greedy(n, s, 0.7, mode) for mode in
                 ("gain", "conductor", "multiplicity") for s in range(args.trials)]
        if args.beam_width:
            w = beam(n, args.beam_width)
            if w is not None:
                words.append(w)
        w = min(words, key=lambda x: (len(x), sum(n-g for g in x)))
        r = validate(n, w)
        r["pratt_passes"] = len(pratt(n))
        r["word"] = w
        rng = random.Random(n)
        for _ in range(5):
            x = list(range(n)); rng.shuffle(x)
            literal(x, w)
        print(json.dumps(r), flush=True)
