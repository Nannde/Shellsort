"""Fresh discovery only: actual insertion on dense ancestor-priority words.

Never reports an all-size bound. No frozen sources or audit files are written.
"""
from __future__ import annotations

import argparse
import json
import math
import random


def reverse_bits(v: int, width: int) -> int:
    z = 0
    for _ in range(width):
        z = 2 * z + (v & 1)
        v >>= 1
    return z


def word(n: int, mode: str = "bitrev") -> list[int]:
    out = []
    q = 1 << ((n - 1).bit_length() - 1)
    while q:
        out.append(q)
        b = q.bit_length() - 1
        if mode in ("bitrev", "asc"):
            for depth in range(b):
                ids = range(1 << depth)
                if mode == "bitrev":
                    ids = [reverse_bits(j, depth) for j in ids]
                for j in ids:
                    g = q + ((2 * j + 1) << (b - depth - 1))
                    if g < n:
                        out.append(g)
        elif mode == "leafbitrev":
            seen = set()
            for j in range(q // 2):
                a = 2 * reverse_bits(j, max(0, b - 1)) + 1
                lo, hi = 0, q
                while hi - lo > 1:
                    m = (lo + hi) // 2
                    if m not in seen:
                        seen.add(m)
                        if q + m < n:
                            out.append(q + m)
                    if a == m:
                        break
                    if a < m:
                        hi = m
                    else:
                        lo = m
        else:
            raise ValueError(mode)
        q //= 2
    assert len(out) == n - 1 and len(set(out)) == n - 1
    return out


def run(x: list[int], w: list[int], details: bool = False):
    a = list(x)
    moves = units = 0
    bands = {}
    right = [0] * len(a)
    for g in w:
        q = 1 << (g.bit_length() - 1)
        for i in range(g, len(a)):
            k = i
            while k >= g and a[k - g] > a[k]:
                z, y = a[k - g], a[k]
                assert z > y
                a[k - g], a[k] = y, z
                k -= g
                moves += 1
                units += z == y + 1
                right[z] += 1
                bands[q] = bands.get(q, 0) + 1
    assert a == sorted(x)
    if details:
        return {"W": moves, "units": units, "max_right": max(right),
                "bands": bands}
    return moves


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=64)
    p.add_argument("--trials", type=int, default=10000)
    p.add_argument("--mode", default="bitrev")
    p.add_argument("--seed", type=int, default=20261019)
    args = p.parse_args()
    n = args.n
    assert n >= 2
    rng = random.Random(args.seed)
    w = word(n, args.mode)
    a = list(range(n))
    rng.shuffle(a)
    now = best = run(a, w)
    best_a = list(a)
    for t in range(args.trials):
        i, j = rng.sample(range(n), 2)
        a[i], a[j] = a[j], a[i]
        val = run(a, w)
        temp = max(0.1, n / 40 * (1 - (t % 2000) / 2000))
        if val >= now or rng.random() < math.exp((val - now) / temp):
            now = val
        else:
            a[i], a[j] = a[j], a[i]
        if now > best:
            best, best_a = now, list(a)
        if (t + 1) % 2000 == 0:
            a, now = list(best_a), best
    result = {"N": n, "mode": args.mode, "trials": args.trials,
              "best_found": run(best_a, w, True), "input": best_a}
    if n % 2 == 0:
        half = n // 2
        paired = list(range(n - 2, -1, -2)) + list(range(n - 1, 0, -2))
        result["descending_paired"] = run(paired, w, True)
    print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    main()
