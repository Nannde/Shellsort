"""Fresh actual-phase checks for OE; never writes frozen audits."""
from collections import defaultdict
from math import gcd, log
from random import Random
from scratch_joint_acquisition_oct19b_pair_population import smooth


def execute(a, g):
    pairs = []
    touched = set()
    matching = True
    for i in range(g, len(a)):
        j = i
        while j >= g and a[j-g] > a[j]:
            pairs.append((a[j], a[j-g]))
            matching &= j not in touched and j-g not in touched
            touched.update((j, j-g))
            a[j-g], a[j] = a[j], a[j-g]
            j -= g
    return pairs, matching


def phase(B, t, rows, seed, spread):
    rng = Random(seed)
    K = B**t
    n = K*rows
    a = list(range(n))
    rng.shuffle(a)
    F0 = sum(abs(i-v) for i, v in enumerate(a))
    m = max(2, (F0+n*K-1)//(n*K))
    hs = smooth(m)
    P = len(hs)
    Q = sum(3*h >= m for h in hs)
    cuts = []
    boundary = interior = 0
    for j in range(t):
        base = B**j
        c = rng.choice([v for v in range(1, K//base) if gcd(v, B) == 1]) if spread else 1
        g = K+base*c
        before = a[:]
        inside = []
        for h in hs:
            moves, matching = execute(a, h*g)
            if 3*h < m:
                assert matching
                inside.extend(moves)
            else:
                boundary += len(moves)
            assert sum(abs(i-v) for i, v in enumerate(a)) <= F0
        expected = before[:]
        execute(expected, g)
        assert a == expected
        interior += len(inside)
        cuts.append((j, g, before, a[:], inside))
    assert boundary*K*m <= 6*t*F0*Q
    groups = 0
    resets = 0
    for shift in rng.sample(range(B), min(3, B)):
        blocks = defaultdict(list)
        for width in (B, 2*B, B*B):
            for v in range(n):
                blocks[(width, (v+shift)//width)].append(v)
        for values in blocks.values():
            I = set(values)
            D = len(I)
            supports = {p: {v} for p, v in enumerate(cuts[0][2]) if v in I}
            total_klogk = 0.0
            reset_mass = 0
            next_symbol = n
            meetings = 0
            internal_moves = 0
            for j, g, before, after, inside in cuts:
                perclass = defaultdict(set)
                for p, s in supports.items():
                    r = p % (B**j)
                    assert perclass[r].isdisjoint(s)
                    perclass[r].update(s)
                old = defaultdict(list)
                new = defaultdict(list)
                for p in supports:
                    old[p % g].append(p)
                for p, v in enumerate(after):
                    if v in I:
                        new[p % g].append(p)
                next_supports = {}
                for r, slots in old.items():
                    out = sorted(new[r])
                    k = len(slots)
                    assert k == len(out)
                    assert all(out[i+1]-out[i] == g for i in range(k-1))
                    if k <= B:
                        assert len({p % (B**(j+1)) for p in out}) == k
                    union = set()
                    for p in slots:
                        assert union.isdisjoint(supports[p])
                        union.update(supports[p])
                    if k <= B:
                        for p in out:
                            next_supports[p] = union
                        total_klogk += k*log(k)
                    else:
                        reset_mass += k
                        resets += 1
                        for p in out:
                            next_supports[p] = {next_symbol}
                            next_symbol += 1
                    meetings += k*(k-1)//2
                    groups += k >= 2
                supports = next_supports
                internal_moves += sum(lo in I and hi in I for lo, hi in inside)
            phi = sum(log(len(s)) for s in supports.values())
            M = D+reset_mass
            assert total_klogk <= phi+reset_mass*log(M)+1e-8
            assert phi <= D*log(M)+1e-8
            assert internal_moves <= P*((D+reset_mass)*log(M)/log(2)+reset_mass)/2+1e-8
            pair_bound = sum((D-delta)*(1+(delta-1)//(B-1))
                             for delta in range(1, D))
            assert meetings <= pair_bound
            assert reset_mass*B <= 2*pair_bound
    return groups, boundary, interior, resets


if __name__ == '__main__':
    histories = groups = boundaries = interiors = resets = 0
    for B, t, rows in ((2, 4, 8), (4, 3, 8), (8, 2, 16), (8, 3, 2)):
        for spread in (False, True):
            for seed in range(10):
                z, b, i, reset = phase(B, t, rows, 99172+seed, spread)
                histories += 1
                groups += z
                boundaries += b
                interiors += i
                resets += reset
    print({'actual_histories': histories, 'nontrivial_projected_groups': groups,
           'paid_boundary_moves': boundaries, 'interior_moves': interiors,
           'overfull_group_resets': resets,
           'all_original_support_inductions': True})
