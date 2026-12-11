"""New exact checks of finite window counts, scans, and rounding.

This does not infer an asymptotic theorem from finite cases or run an
old source audit.
"""
from heapq import heappop, heappush
from math import comb, isqrt
from pathlib import Path
from random import Random
import json


def apery(gens):
    m = min(gens)
    inf = m*max(gens)+1
    w = [0]+[inf]*(m-1)
    todo = [(0, 0)]
    while todo:
        value, r = heappop(todo)
        if value != w[r]:
            continue
        for g in gens:
            s = (r+g) % m
            if value+g < w[s]:
                w[s] = value+g
                heappush(todo, (value+g, s))
    return w


def main():
    rng = Random(27102783)
    counts = dict(numerical_windows=0, counting_gates=0,
                  exact_scan_words=0, integer_tradeoff_parameters=0,
                  constructed_sparse_words=0)
    for ell in range(3, 65):
        for beta in range(2, ell+1):
            available = list(range(beta, ell))
            for _ in range(2):
                selected = rng.sample(available, min(len(available), rng.randrange(5)))
                w = apery(selected+[ell, ell+1])
                k, r = (ell-1)//beta, len(selected)
                represented = sum(x >= w[x % len(w)] for x in range(ell))
                assert represented <= comb(k+r, r)
                if comb(k+r, r) < beta:
                    assert max(w) >= ell
                    counts['counting_gates'] += 1
                counts['numerical_windows'] += 1
    for N in range(4, 257):
        word = [1]+[rng.randrange(1, N) for _ in range(30)]
        P = len({g for g in word if g*g < N})
        scans = sum(N-g for g in word)
        assert 2*scans >= N*P
        counts['exact_scan_words'] += 1
    for L in (64, 65, 80, 127, 128, 256, 511, 1024, 4096, 65536):
        limit = (L//64)**2
        choices = {1, limit, max(1, limit//2), max(1, isqrt(limit))}
        for P in sorted(choices):
            t = isqrt(P)
            if t*t < P:
                t += 1
            a, u = L//4, L//(16*t)
            assert 32*t <= L and u >= 2
            assert a+t*u < L/2
            assert 32*t*u >= L
            assert t*u < a
            counts['integer_tradeoff_parameters'] += 1
            if L <= 1024:
                N = 1 << L
                small = {1}
                while len(small) < P:
                    small.add(rng.randrange(1, 1 << (L//2)))
                word = list(small)+[N-1, N-2, N-1]
                rng.shuffle(word)
                windows = []
                for j in range(t):
                    beta, ell = 1 << (a+j*u), 1 << (a+(j+1)*u)
                    r = len({g for g in word if beta <= g < ell})
                    windows.append((r, beta, ell))
                r, beta, ell = min(windows)
                assert r*t <= P
                k = (ell-1)//beta
                assert k == (1 << u)-1
                assert comb(k+r, r) < beta
                assert 2*sum(N-g for g in word) >= N*P
                counts['constructed_sparse_words'] += 1
    Path(__file__).with_suffix('.json').write_text(json.dumps(counts, indent=2))
    print(json.dumps(counts))


if __name__ == '__main__':
    main()
