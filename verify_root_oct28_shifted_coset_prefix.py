"""Actual nonzero-coset histories compatible with the large-gcd filter."""
from math import gcd
from pathlib import Path
import json


def coset_first(h, D):
    return D*((h+3+D-1)//D)-3


def make_source(n, D, c):
    A = c//5
    assert c % (5*D) == 0
    raw = [i-A*((-i) % D)+A*(D-1)//2 for i in range(n)]
    order = sorted(range(n), key=raw.__getitem__)
    assert all(raw[order[i]] < raw[order[i+1]] for i in range(n-1))
    ranks = [0]*n
    for rank, pos in enumerate(order):
        ranks[pos] = rank
    return ranks


def run(a, word):
    a = list(a)
    W = C = B = 0
    for g in word:
        for i in range(g, len(a)):
            B += 1
            key, j = a[i], i
            while j >= g:
                C += 1
                if a[j-g] <= key:
                    break
                a[j] = a[j-g]
                j -= g
                W += 1
            a[j] = key
    return a, (W, C, B)


def phase_count(n, D, c):
    A, g = c//5, c-5
    total = 0
    for k in range(1, (n-1)//g+1):
        available = n-k*g
        for j in range(D):
            delta = k*g-A*((j+5*k) % D-j)
            if delta < 0:
                physical_residue = (-j) % D
                total += max(0, (available-1-physical_residue)//D+1)
    return total


def main():
    audit = dict(real_originals=0, held_passes=0, charged_passes=0,
                 full_completions=0, production_adjacent_checks=0,
                 exact_regime_bounds=0)
    examples = []
    for D in [8, 16, 32]:
        # Calibrates the source and all genuine passes at modest physical
        # sizes; it does not substitute this cutoff for production drift.
        K, H = 4, 16
        n = 256*K*D*D
        h = (n-1)//2
        prefix = []
        previous = None
        while h > 64*K*D:
            q = coset_first(h, D)
            while q < h+h//K and previous is not None and gcd(previous,q)**3 > h:
                q += D
            assert q < h+h//K
            if previous is not None:
                assert gcd(previous,q)**3 <= h
            prefix += [q, q-2]
            previous = q
            h = K*h//(K+1)-2
        c = 5*D*((h+3+5*D-1)//(5*D))
        assert h <= c-3 < h+h//K and gcd(previous,c-3)**3 <= h
        assert n >= 4*D*(c-5)
        x = make_source(n, D, c)
        y, paid = run(x, prefix+[c-3])
        assert x == y and paid[0] == 0 and paid[1] == paid[2]
        z, target = run(y, [c-5])
        assert target[0] == phase_count(n, D, c)
        assert 80*target[0] >= n*D
        audit['real_originals'] += 1
        audit['held_passes'] += len(prefix)+1
        audit['charged_passes'] += 1
        full = None
        if D == 8:
            tail = []
            previous = c-3
            hn = K*h//(K+1)-2
            while hn >= H:
                q = hn if hn % 2 else hn+1
                while q < hn+hn//K and gcd(previous,q)**3 > hn:
                    q += 2
                assert q < hn+hn//K
                tail += [q,q-2]
                previous = q
                hn = K*hn//(K+1)-2
            tail.append(1)
            done, rest = run(z, tail)
            assert done == list(range(n))
            full = tuple(paid[i]+target[i]+rest[i] for i in range(3))
            audit['full_completions'] += 1
        examples.append(dict(n=n, D=D, target_anchor=c-3,
                             prefix_W_C_scans=paid, target_W_C_scans=target,
                             full_W_C_scans=full))

    # Exact constants for the two-regime feasibility proof.
    K, H = 1 << 16, 1 << 480
    assert K*H >= 1 << 496
    assert (1 << 30)**8*256 < K*H  # high-regime rejected fraction <1/2
    assert K*H >= 1 << 18          # target automatically in low regime
    audit['exact_regime_bounds'] += 2
    # Genuine adjacent production blocks, at many scales on both sides
    # of the threshold. Each old_h is the initial h for N=2old_h+1.
    regime_counts = {'low': 0, 'high': 0}
    for exponent in range(480, 497, 4):
        D = 1 << exponent
        for h_exponent in range(exponent+22, 2*exponent+20, 11):
            old_h = (1 << h_exponent)+12345
            p = coset_first(old_h, D)
            assert p < old_h+old_h//K
            h = K*old_h//(K+1)-2
            assert h > 32*K*D
            q = coset_first(h, D)
            trials = 1
            while gcd(p,q)**3 > h:
                q += D
                trials += 1
            assert q < h+h//K and q < p-2
            assert p-q < 4*h//K+1
            assert gcd(p,q) <= (p-q)//D
            low = 64*h*h <= (K*D)**3
            if low:
                assert gcd(p,q)**3 <= h
                regime_counts['low'] += 1
            else:
                regime_counts['high'] += 1
            assert gcd(p,q)**3 <= h
            audit['production_adjacent_checks'] += 1
    result = dict(status='PASS', counts=audit, examples=examples,
                  production_regimes=regime_counts,
                  scope='shifted-coset support lower; not a lower for every filtered word')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
