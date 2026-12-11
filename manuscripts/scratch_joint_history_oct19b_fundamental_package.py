"""Fresh one-scan fundamental acquisition package search.

Each purchased g has literal retained 2g and 3g, and its one-step Apéry
update is exact.  Prices are pass counts, so this tests arithmetic
package reuse without importing old search/verifier drivers.
"""
import argparse
import json
import math
import numpy as np


def build(q, exponent, merit):
    idx = np.arange(q, dtype=np.int64)
    w = idx*(q+1)
    target = q**exponent
    word = []
    interval_price = 0.
    prices = []
    while int(w.max())-q+1 > target:
        low = np.maximum((w[(2*idx) % q]+1)//2,
                         (w[(3*idx) % q]+2)//3)
        g = idx+q*np.maximum(0, (low-idx+q-1)//q)
        candidates = np.flatnonzero((idx > 0) & (g < w))
        c = int(w.max())-q+1
        genus = int(w.sum())
        best = None
        for r in candidates:
            h = int(g[r])
            wp = np.minimum(w, h+w[(idx-h) % q])
            cp = int(wp.max())-q+1
            gp = int(wp.sum())
            if merit == 'conductor':
                score = (c-cp, genus-gp, -h)
            elif merit == 'genus':
                score = (genus-gp, c-cp, -h)
            else:
                score = ((genus-gp)/(1+math.log2(max(h,2))), c-cp, -h)
            if best is None or score > best[0]:
                best = score, h, wp
        _, h, wp = best
        # True current interval-packing certificate for this matching pass.
        shifts = np.arange(1,h+1,dtype=np.int64)
        a = h-shifts
        b = h+shifts
        ok = (a>=w[a % q]) & (b>=w[b % q])
        changes = np.diff(np.concatenate(([False],ok,[False])).astype(np.int8))
        starts = np.flatnonzero(changes==1)+1
        ends = np.flatnonzero(changes==-1)
        rho = float(np.min(starts/(starts+ends)))
        interval_price += rho
        prices.append(rho)
        w = wp
        word.append(h)
    return dict(q=q, merit=merit, exponent=exponent, passes=len(word),
                passes_over_log2q=len(word)/math.log2(q),
                passes_over_log2q_sq=len(word)/math.log2(q)**2,
                interval_move_price=interval_price,
                price_over_log2q_sq=interval_price/math.log2(q)**2,
                prices=prices if q<=64 else None,
                conductor=int(w.max())-q+1, word=word if q<=64 else None)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--js', type=int, nargs='+', default=[5,6,7,8,9,10])
    ap.add_argument('--exponent', type=float, default=1.35)
    ap.add_argument('--merit', choices=['genus','conductor','small'], default='genus')
    args = ap.parse_args()
    for j in args.js:
        print(json.dumps(build(2**j,args.exponent,args.merit)),flush=True)
