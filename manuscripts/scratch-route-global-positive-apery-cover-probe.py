"""Low-Apéry cyclic translate-cover diagnostics on the actual greedy child."""
from importlib.util import spec_from_file_location, module_from_spec
from subprocess import check_output
from fractions import Fraction
import re

s = spec_from_file_location('independent', 'scratch-route-global-positive-sparse-paid-check.py')
I = module_from_spec(s)
s.loader.exec_module(I)


def cover(a, t):
    e = len(a)
    full = (1 << e)-1
    mask = sum(1 << r for r, value in enumerate(a) if value <= t)
    remaining = full
    shifts = []
    while remaining:
        best_count, best_u, best_mask = -1, None, None
        for u in range(e):
            rotated = ((mask << u) | (mask >> (e-u))) & full
            score = (rotated & remaining).bit_count()
            if score > best_count:
                best_count, best_u, best_mask = score, u, rotated
        assert best_count > 0
        shifts.append(best_u)
        remaining &= ~best_mask
    return shifts, mask.bit_count()


def run(maxJ=12):
    for J in range(4, maxJ+1):
        q, R = 2**J, 2**J+1
        output = check_output(['./scratch-route-global-positive-sparse-node.exe',
                               str(J), '2', '2', str(J), 'word'], text=True)
        word = tuple(map(int, re.search(r'word=([0-9,]+)', output)[1].strip(',').split(',')))
        child = []
        for g in word:
            if g % 2:
                break
            child.append(g//2)
        a = I.apery(q//2, [q//2, R]+child)
        C = max(a)-q//2+1
        rows = []
        for fraction in (Fraction(1, 8), Fraction(3, 20), Fraction(1, 6)):
            t = int(fraction*C)+R
            shifts, density = cover(a, t)
            K = max(C, (2*C+R+2)//3)
            coins = [q, R]+[2*g for g in child]
            for u in shifts:
                g = 2*u+1
                g += q*max(0, (K-g+q-1)//q)
                assert K <= g < K+q
                w = I.apery(q, coins)
                assert all(z*g >= w[z*g % q] for z in (2, 3))
                coins.append(g)
            result = max(I.apery(q, coins))-q+1
            assert result <= R+K+2*t
            rows.append(dict(t_formula=str(fraction)+' C + R', density=round(density/len(a), 5),
                             cover=len(shifts), conductor=result))
        print(dict(J=J, childC=C, covers=rows), flush=True)


if __name__ == '__main__':
    import sys
    run(int(sys.argv[1]) if len(sys.argv)>1 else 12)
