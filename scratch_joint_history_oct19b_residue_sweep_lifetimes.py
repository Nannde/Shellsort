"""Fresh whole-history probes for the actual single residue sweep.

No registered verifier is run.  Input mutations stay within the exact
entry poset <d,d+1>; every measured fee is from one literal complete word.
This is exploratory evidence, not an asymptotic bound.
"""
import argparse
import importlib.util
import json
import math
from random import Random
from heapq import heappush, heappop
import numpy as np


spec = importlib.util.spec_from_file_location(
    'sweep_constructor', 'scratch-route-global-word-continuation-residue-sweep.py')
sweep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sweep)


def entry(n, d, rng, mode='random'):
    if mode != 'random':
        j = d.bit_length()-1
        if mode == 'runner-random':
            priority = list(range(d))
            rng.shuffle(priority)
        elif mode == 'runner-reverse':
            priority = list(reversed(range(d)))
        elif mode == 'runner-bitreverse':
            priority = [int(format(r, '0%db' % j)[::-1], 2) for r in range(d)]
        else:
            raise ValueError(mode)
        indeg = np.array([(i >= d)+(i >= d+1) for i in range(n)], dtype=np.int64)
        queue = []
        for i in range(d):
            heappush(queue, (priority[i], i))
        x = np.empty(n, dtype=np.int64)
        for rank in range(n):
            _, i = heappop(queue)
            x[i] = rank
            for k in (i+d, i+d+1):
                if k < n:
                    indeg[k] -= 1
                    if indeg[k] == 0:
                        heappush(queue, (priority[k % d], k))
        return x
    x = np.arange(n, dtype=np.int64)
    rng.shuffle(x)
    for g in (d, d+1):
        for r in range(min(g, n)):
            x[r::g] = np.sort(x[r::g])
    return x


def run(x, word, details=False):
    y = x.copy()
    n = len(y)
    total = 0
    by_level = {}
    if details:
        key_touches = np.zeros(n, dtype=np.int64)
        qdrops = {}
        numeric_span = {}
    for g in word:
        if g >= n:
            continue
        p = np.flatnonzero(y[:-g] > y[g:])
        # Fundamental entry means these are exactly all successful swaps,
        # and no two share a physical endpoint in this actual pass.
        assert not np.intersect1d(p, p+g).size
        k = (g & -g).bit_length()-1
        by_level[k] = by_level.get(k, 0)+len(p)
        total += len(p)
        a, b = y[p].copy(), y[p+g].copy()
        if details:
            key_touches[a] += 1
            key_touches[b] += 1
            qdrops[k] = qdrops.get(k, 0)+2*g*int(np.sum(a-b))
            numeric_span[k] = numeric_span.get(k, 0)+int(np.sum(a-b))
        y[p], y[p+g] = b, a
    if details:
        return dict(W=total, by_v2=by_level, square_displacement_drop=qdrops,
                    numeric_span_sum=numeric_span,
                    key_touch_quantiles=np.quantile(key_touches,
                        [0,.5,.9,.99,1]).tolist())
    return total


def probe(d, n, steps, seed, mode='random'):
    rng = Random(seed)
    word = sweep.build(d)['word']
    x = entry(n, d, rng, mode)
    score = run(x, word)
    initial = score
    pos = np.argsort(x)
    accepted = 0
    for it in range(steps):
        a = rng.randrange(n-1)
        p, q = int(pos[a]), int(pos[a+1])
        h = abs(p-q)
        # h in <d,d+1> iff h >= (h mod d)(d+1).
        if h >= (h % d)*(d+1):
            continue
        x[p], x[q] = x[q], x[p]
        fee = run(x, word)
        if fee >= score:
            score = fee
            pos[a], pos[a+1] = q, p
            accepted += 1
        else:
            x[p], x[q] = x[q], x[p]
    assert all(np.all(x[:-g] < x[g:]) for g in (d,d+1) if g<n)
    ans = dict(d=d, n=n, mode=mode, passes=len(word), attempts=steps, accepted=accepted,
               initial_W=initial, W_per_N=score/n,
               W_per_N_log2d=score/(n*math.log2(d)),
               W_per_N_log2d_sq=score/(n*math.log2(d)**2),
               lifetime=run(x, word, True))
    return ans


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--ds', type=int, nargs='+', default=[16,32,64])
    ap.add_argument('--steps', type=int, default=1000)
    ap.add_argument('--n-factor', type=float, default=1)
    ap.add_argument('--mode', default='random', choices=['random', 'runner-random',
        'runner-reverse', 'runner-bitreverse'])
    args = ap.parse_args()
    for d in args.ds:
        print(json.dumps(probe(d, int(args.n_factor*d*d), args.steps,
                               2026101900+d, args.mode)), flush=True)
