"""Large exact-integer directed-digit dual probes on true median batches.

Only exploratory; neither an audit nor an asymptotic certificate.
"""
from random import Random
import numpy as np


def median(values):
    if not values:
        return ()
    k = len(values)//2
    return (values[k],)+median(values[:k])+median(values[k+1:])


def counts(z):
    q = len(z)
    a = np.zeros(q, dtype=np.int64)
    a[1:] = np.cumsum(1-z[1:])
    a -= np.min(a)
    assert z[0] == 2+a[-1]-a[0]
    return a


def chips(a):
    z = 1+np.roll(a, 1)-a
    z[0] += 1
    return z


def trace(a, word):
    q = len(a)
    ids = np.arange(q)
    positions = ids.copy()
    fees = np.zeros(q, dtype=np.int64)
    for g in word:
        t, s = divmod(g, q)
        prefix = np.concatenate(([0], np.cumsum(np.tile(chips(a), 2))))
        e = s-t-(prefix[q+ids+1]-prefix[q+ids+1-s])
        u = np.maximum(0, e)
        left, right = e[positions] >= 0, e[(positions+s) % q] > 0
        assert not np.any(left & right)
        positions = (positions+s*(right.astype(np.int64)-left.astype(np.int64))) % q
        fees += left
        a = a-u+np.roll(u, -s)
        a -= np.min(a)
        assert np.min(chips(a)) >= 0
    return fees


def run(q, trials=300, cap=None):
    rng = Random(2026101707+q)
    ids = np.arange(q)
    delta = (ids[:, None]-ids[None, :]) % q
    toll = -np.array([i.bit_count() for i in range(q)], dtype=np.int64)
    table = toll[delta]
    derivative = toll[(delta+1) % q]-table
    c = q*(q-1) if cap is None else q*(cap+1)
    h = (c+1)//2
    word = median(tuple(g for g in range(h, h+q) if g//q < g % q))
    max_price = None
    max_fee = 0
    for trial in range(trials):
        z = np.zeros(q, dtype=np.int64)
        if trial < min(q, trials//2):
            z[trial] = q+1
        else:
            support = rng.sample(range(q), rng.randrange(2, min(q, 16)+1))
            for _ in range(q+1):
                z[rng.choice(support)] += 1
        a = counts(z)
        if cap is not None:
            a = np.minimum(a, cap)
            z = chips(a)
        fees = trace(a, word)
        if trial < 3 and q <= 64:
            import importlib.util
            spec = importlib.util.spec_from_file_location('literal_marker', 'scratch_root_halfband_marker_probe.py')
            literal = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(literal)
            literal_fee = {r: f for r, f, disp in literal.marker_fees(tuple(map(int,a)), word, h)}
            assert all(int(fees[r]) == f for r, f in literal_fee.items())
        score = z @ table
        H = int(np.max(score))
        drift = np.max(score[None, :]+derivative, axis=1)-H
        legal = z > 0
        price = fees-drift
        rr = int(np.argmax(np.where(legal, price, -10**12)))
        max_fee = max(max_fee, int(np.max(fees[legal])))
        if max_price is None or price[rr] > max_price['price']:
            max_price = dict(price=int(price[rr]), fee=int(fees[rr]),
                             drift=int(drift[rr]), residue=rr,
                             chips=z.tolist(), trial=trial)
    print(dict(q=q, trials=trials, cap=cap, passes=len(word),
               max_fee=max_fee, witness=max_price,
               scope='sampled exact directed-dual residual; no uniform bound'),
          flush=True)


if __name__ == '__main__':
    import sys
    for q in tuple(map(int, sys.argv[1:])) or (16, 32, 64, 128, 256):
        run(q, 100)
