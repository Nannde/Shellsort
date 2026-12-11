"""New exact multi-law moment selection on real insertion histories.

Small temperatures calibrate the transfer identities, not the enormous
production cutoff or the asymptotic theorem.
"""
from fractions import Fraction as F
from pathlib import Path
from random import Random
import json


def Q(x):
    return sum((key-i)**2 for i, key in enumerate(x))


def pass_copy(x, g):
    x = x[:]
    W = C = 0
    for i in range(g, len(x)):
        key, j = x[i], i
        while j >= g:
            C += 1
            if x[j-g] < key:
                break
            x[j] = x[j-g]
            W += 1
            j -= g
        x[j] = key
    return x, (W, C, max(0, len(x)-g))


def main():
    rng = Random(27102767)
    stats = dict(families=0, original_laws=0, weighted_atoms=0,
                 chosen_prefix_steps=0, moment_transfers=0,
                 actual_passes=0, moves=0, comparisons=0, scans=0,
                 exact_cooling_constant_cases=0)
    for N in (12, 17, 24, 33):
        for L in (1, 2, 3, 5, 9):
            p = max(1, (L-1).bit_length())
            atoms = []
            for law in range(L):
                for j in range(3):
                    x = list(range(N))
                    rng.shuffle(x)
                    atoms.append((law, F(j+1, 6), x))
            stats['families'] += 1
            stats['original_laws'] += L
            stats['weighted_atoms'] += len(atoms)
            for h in range(N//2, 2, -1):
                gaps = list(range(h if h % 2 else h+1, 2*h, 2))
                M = sum(weight*Q(x)**p for _, weight, x in atoms)
                lower = sum(weight*Q(x)**(p-1) for _, weight, x in atoms)
                assert lower**p <= L*M**(p-1) if p > 1 else lower == L
                trials = []
                for g in gaps:
                    nxt, moment = [], F(0)
                    for law, weight, x in atoms:
                        y, fee = pass_copy(x, g)
                        q, qy = Q(x), Q(y)
                        assert qy <= q
                        assert qy**p <= q**(p-1)*qy
                        assert fee[0]**2*g*g <= 4*N*q
                        assert fee[1] <= fee[0]+fee[2]
                        moment += weight*qy**p
                        nxt.append((law, weight, y, fee))
                        stats['moment_transfers'] += 1
                    trials.append((moment, g, nxt))
                chosen = min(trials, key=lambda t: (t[0], t[1]))
                assert chosen[0] <= sum(t[0] for t in trials)/len(trials)
                atoms = []
                for law, weight, y, fee in chosen[2]:
                    atoms.append((law, weight, y))
                    for key, val in zip(('moves', 'comparisons', 'scans'), fee):
                        stats[key] += val
                    stats['actual_passes'] += 1
                stats['chosen_prefix_steps'] += 1
            for _, _, x in atoms:
                y, fee = pass_copy(x, 1)
                assert y == list(range(N))
                for key, val in zip(('moves', 'comparisons', 'scans'), fee):
                    stats[key] += val
                stats['actual_passes'] += 1
    delta = F(1, 1024)
    for p in range(1, 65):
        alpha = 1-delta/(8*p)
        assert alpha**(2*p) >= 1-delta/4 >= 1-15*delta/16
        assert F(2**51, 2**65) == delta/16
        H = 16384*p
        for h in (H, H+1, 2*H, 100*H):
            z = alpha*h
            following = -(-z.numerator//z.denominator)
            assert following <= h-delta*h/(16*p)
            assert following < h
        stats['exact_cooling_constant_cases'] += 1
    Path(__file__).with_suffix('.json').write_text(json.dumps(stats, indent=2))
    print(json.dumps(stats))


if __name__ == '__main__':
    main()
