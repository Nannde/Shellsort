"""Exact q-periodic ordinary Shellsort histories on affine permutations.

x(i+q)=x(i)+q, with x(0),...,x(q-1) distinct modulo q.  Finite long
restrictions followed by rank normalization have the same interior
history; hence fees below are genuine limiting successful moves per N.
This is a new diagnostic, not a registered verifier or asymptotic claim.
"""
import argparse
import json
import math
import numpy as np


def reflected(q):
    bits = q.bit_length()-1
    for i in range(q):
        a = i ^ (i >> 1)
        r = 0
        for _ in range(bits):
            r = 2*r+(a & 1)
            a >>= 1
        yield r


def srword(q, b=1):
    idx = np.arange(q, dtype=np.int64)
    w = idx*(b*q+1)
    word = []
    for r in reflected(q):
        if r == 0:
            continue
        lower = max((int(w[2*r % q])+1)//2,
                    (int(w[3*r % q])+2)//3, r)
        g = r+q*max(0, (lower-r+q-1)//q)
        if g < w[r]:
            word.append(g)
            w = np.minimum(w, g+w[(idx-g) % q])
    return word, int(w.max())-q+1


def affine_pass(x, g):
    q = len(x)
    r = np.arange(q, dtype=np.int64)
    s = (r+g) % q
    shift = ((r+g)//q)*q
    p = np.flatnonzero(x > x[s]+shift)
    if np.intersect1d(p, s[p]).size:
        raise ValueError('pass is not actually matching')
    a, b = x[p].copy(), x[s[p]].copy()+shift[p]
    x[p] = b
    x[s[p]] = a-shift[p]
    return len(p)


def affine_fee_formula(q, g):
    """Exact successful edges/period before any earlier passes.

    For g=a*q+t, 0<=t<q, the affine source has q-t inverted edges iff
    0<=a<t; otherwise this pass is inert.  This formula is only for the
    initial affine source, so it is not used as an ALL-history bound.
    """
    a, t = divmod(g, q)
    return 0 if t == 0 or a >= t else q-t


def run(q):
    word, c = srword(q)
    # This literal affine permutation holds q and q+1 on the whole Z.
    x = -np.arange(q, dtype=np.int64)*(q-1)
    initial = x.copy()
    total = 0
    initial_formula = sum(affine_fee_formula(q,g) for g in word)
    levels = {}
    ranges = {}
    for g in word:
        k = (g & -g).bit_length()-1
        fee = affine_pass(x, g)
        levels[k] = levels.get(k, 0)+fee
        total += fee
        if k not in ranges:
            ranges[k] = [g,g]
        else:
            ranges[k][0] = min(ranges[k][0],g)
            ranges[k][1] = max(ranges[k][1],g)
    assert len(np.unique(x % q)) == q
    assert int(x.sum()) == int(initial.sum())
    j = math.log2(q)
    return dict(q=q, passes=len(word), conductor=c, conductor_over_q=c/q,
                W_per_N=total/q, W_per_N_log2q=total/(q*j),
                W_per_N_log2q_sq=total/(q*j*j),
                initial_formula_W_per_N=initial_formula/q,
                by_v2_per_N={k:v/q for k,v in levels.items()},
                physical_gap_ranges=ranges)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--js', type=int, nargs='+', default=[5,6,7,8,9,10,11,12])
    args = ap.parse_args()
    for j in args.js:
        print(json.dumps(run(2**j)), flush=True)
