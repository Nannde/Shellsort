"""Finite-translate filter obstruction: parameters, source, real histories."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json


def parameters(shifts):
    shifts = tuple(sorted(set(shifts)))
    B = len(shifts)
    M = max(map(abs, shifts), default=0)
    ell = (B+M+3).bit_length()
    a = 2*M+3
    r = a+2
    b = max([1]+[abs(a-s) for s in shifts])
    H = 1 << (480+48*ell)
    return shifts, B, M, ell, a, r, b, H


def allowed(previous, q, h, shifts):
    return previous is None or all(gcd(previous+s,q+s)**3 <= h for s in shifts)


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
    return a, (W,C,B)


def ordinary_source(n, D, r, c):
    A = c//r
    assert c % (r*D) == 0
    raw = [i-A*((-i) % D)+A*(D-1)//2 for i in range(n)]
    order = sorted(range(n), key=raw.__getitem__)
    assert all(raw[order[i]] < raw[order[i+1]] for i in range(n-1))
    result = [0]*n
    for rank, pos in enumerate(order):
        result[pos] = rank
    return result


def exact_target(n, D, r, c):
    A, g = c//r, c-r
    W = 0
    for k in range(1, (n-1)//g+1):
        available = n-k*g
        for j in range(D):
            if k*g-A*((j+r*k) % D-j) < 0:
                residue = (-j) % D
                W += max(0, (available-1-residue)//D+1)
    return W


def main():
    counts = dict(parameter_certificates=0, translated_gcd_checks=0,
                  real_originals=0, held_passes=0, target_passes=0,
                  complete_histories=0)
    sets = [[], [0], [0,3], [-1,0,1], [-5,-2,0,3,7],
            list(range(8)), list(range(-20,21)), [0, 10**6, -(10**6)]]
    K = 1 << 16
    for requested in sets:
        shifts, B, M, ell, a, r, b, H = parameters(requested)
        assert a not in shifts and a % 2 == 1 and r == a+2
        reject_bound = Fraction(B, 1 << (14+4*ell))+Fraction(B, 1 << (317+36*ell))
        assert reject_bound < Fraction(1,1 << 14)
        assert K*H > (1 << 248)*max(1,B)**8*b**9
        assert K*H >= (1 << 18)*b**3*r*r
        assert H >= 4*r and H > 2*M
        counts['parameter_certificates'] += 1
        D = H
        for extra in [24, 40, 100, 200, H.bit_length()//2, H.bit_length()-20]:
            old_h = D << extra
            if old_h <= 128*K*r*D:
                continue
            p = D*((old_h+a+D-1)//D)-a
            assert old_h <= p < old_h+old_h//K
            h = K*old_h//(K+1)-2
            q = D*((h+a+D-1)//D)-a
            while not allowed(p,q,h,shifts):
                q += D
            assert q < h+h//K and q < p-2
            for s in shifts:
                G = gcd(p+s,q+s)
                assert gcd(G,D) <= abs(a-s) <= b
                assert G <= b*((p-q)//D)
                assert G**3 <= h
                counts['translated_gcd_checks'] += 1

    examples = []
    for requested,D in [([0,3],16), ([0,1,2,3],32)]:
        shifts, _, _, _, a, r, _, _ = parameters(requested)
        toyK, toyH = 4, 64
        n = 32*toyK*r*D*D
        h = (n-1)//2
        prefix = []
        previous = None
        while h > 2*toyK*r*D:
            q = D*((h+a+D-1)//D)-a
            while q < h+h//toyK and not allowed(previous,q,h,shifts):
                q += D
            assert q < h+h//toyK
            prefix += [q,q-2]
            previous = q
            h = toyK*h//(toyK+1)-2
        c = r*D*((h+a+r*D-1)//(r*D))
        assert h <= c-a < h+h//toyK and allowed(previous,c-a,h,shifts)
        assert n >= 4*D*(c-r) and D > r
        x = ordinary_source(n,D,r,c)
        y, paid = run(x, prefix+[c-a])
        assert x == y and paid[0] == 0 and paid[1] == paid[2]
        z, charged = run(y, [c-r])
        assert charged[0] == exact_target(n,D,r,c)
        assert 16*r*charged[0] >= n*D
        counts['real_originals'] += 1
        counts['held_passes'] += len(prefix)+1
        counts['target_passes'] += 1
        full = None
        if D == 16:
            previous = c-a
            hn = toyK*h//(toyK+1)-2
            tail = []
            while hn >= toyH:
                q = hn if hn % 2 else hn+1
                while q < hn+hn//toyK and not allowed(previous,q,hn,shifts):
                    q += 2
                assert q < hn+hn//toyK
                tail += [q,q-2]
                previous = q
                hn = toyK*hn//(toyK+1)-2
            tail.append(1)
            done, rest = run(z, tail)
            assert done == list(range(n))
            full = tuple(paid[i]+charged[i]+rest[i] for i in range(3))
            counts['complete_histories'] += 1
        examples.append(dict(shifts=shifts, escape_offset=a, N=n, D=D,
                             prefix_W_C_scans=paid, target_W_C_scans=charged,
                             full_W_C_scans=full))
    result = dict(status='PASS', counts=counts, examples=examples,
                  scope='every fixed finite translate set, with analytic proof; not growing sets or min over words')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
