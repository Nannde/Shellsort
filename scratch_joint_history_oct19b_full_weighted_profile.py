"""Fresh full-pass profile construction; no asymptotic claim or old replay.

Prices sum interval-packing certificates of ALL missing multiples, while
one real complete insertion pass pays exactly one scan.  The semigroup
update includes all multiples of the purchased gap.
"""
import argparse
import json
import math
import numpy as np


def add_gap(w, g):
    q = len(w)
    h = math.gcd(q, g)
    m = q // h
    ans = w.copy()
    shifts = np.arange(m, dtype=np.int64) * g
    for r in range(h):
        idx = (r + shifts) % q
        z = w[idx] - shifts
        left = np.minimum.accumulate(z)
        right = np.minimum.accumulate(z[::-1])[::-1]
        best = left.copy()
        if m > 1:
            best[:-1] = np.minimum(best[:-1], right[1:] + m*g)
        ans[idx] = shifts + best
    return ans


def prices(w):
    q = len(w)
    c = int(w.max()) - q + 1
    pos = np.arange(2*c+1, dtype=np.int64)
    held = pos >= w[pos % q]
    rho = np.zeros(c, dtype=float)
    for L in np.flatnonzero(~held[:c]):
        rho[L] = 1.
        d = np.arange(1, L+1)
        ok = held[L-d] & held[L+d]
        edges = np.diff(np.concatenate(([False], ok, [False])).astype(np.int8))
        a = np.flatnonzero(edges == 1) + 1
        b = np.flatnonzero(edges == -1)
        if len(a):
            rho[L] = min(1., float(np.min(a/(a+b))))
    return c, rho


def build(q, policy, exponent, trace=False):
    w = np.arange(q, dtype=np.int64)*(q+1)
    word = []
    hole_counts = []
    total = 0.
    target = q**exponent
    while int(w.max())-q+1 > target:
        c, rho = prices(w)
        genus = float(w.sum()/q - (q-1)/2)
        best = None
        # Every current hole is a permitted FULL-pass candidate.
        for g in np.flatnonzero(rho):
            g = int(g)
            wp = add_gap(w, g)
            cp = int(wp.max()) - q + 1
            gp = float(wp.sum()/q - (q-1)/2)
            fee = float(rho[g::g].sum())
            if policy == 'genus':
                merit = (genus-gp)/(fee+1)
            elif policy == 'log':
                merit = math.log((genus+1)/(gp+1))/(fee+1)
            else:
                merit = (c-cp)/(fee+1)
            score = (merit, (genus-gp)/(fee+1), -cp, -fee, g)
            if best is None or score > best[0]:
                best = score, g, wp, cp, fee
        _, g, w, cp, fee = best
        word.append(g)
        hole_counts.append(int(np.count_nonzero(rho[g::g])))
        total += fee
        if trace:
            print(json.dumps(dict(q=q, before=c, g=g, after=cp,
                                  move_price=fee, cumulative=total)), flush=True)
    return dict(q=q, policy=policy, target_exponent=exponent,
                conductor=int(w.max())-q+1, passes=len(word),
                move_price=total, total_price=total+len(word),
                divided_ln2=(total+len(word))/math.log(q)**2, word=word,
                missing_multiplier_counts=hole_counts)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-j', type=int, default=6)
    ap.add_argument('--min-j', type=int, default=3)
    ap.add_argument('--policy', choices=['genus', 'log', 'conductor'], default='log')
    ap.add_argument('--exponent', type=float, default=1.35)
    ap.add_argument('--trace', action='store_true')
    args = ap.parse_args()
    for j in range(args.min_j, args.max_j+1):
        print(json.dumps(build(2**j, args.policy, args.exponent, args.trace)), flush=True)
