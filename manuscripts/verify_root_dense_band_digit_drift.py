"""New 517 exact tests: additive witnesses, whole histories and positive drift.

Independent ordinary insertion and pair-count inventories are crosschecked.
All-size proof is in the note; old verifiers/audits are not rerun.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from random import Random
from math import isqrt
import json
from scratch_root_dense_band_digit_drift import (
    odd_band, ceil_root, drift_parameters, offset_basis, digit_representation,
    anchors, connector, residue_witness, exact_apery, binary_inventory,
    energy_lower_bound, binary_lower_bound, connector_move_upper,
)
from scratch_root_uniform_annealed_word_constructor import ordinary_word
from scratch_root_fixed_annealed_input_schedule import literal
from scratch_root_fast_affine_pass import step
from scratch_root_periodic_odd_gap_annealing import positive_span_sum


def Q(x):
    return sum((a-i)**2 for i, a in enumerate(x))


def P(v):
    return sum(a*a for a in v)


def max_inversion_span(x):
    positions = [0]*len(x)
    for i, rank in enumerate(x):
        positions[rank] = i
    seen = -1; answer = 0
    for i in positions:
        answer = max(answer, seen-i); seen = max(seen, i)
    return answer


def extreme_sorted(k, q):
    levels = [0]*(k//2) + [q-1]*(k-k//2)
    excess = sum(levels) - (q-1)*(k-1)//2
    for i in range(k//2, k):
        take = min(levels[i], excess); levels[i] -= take; excess -= take
        if not excess:
            break
    y = sorted(r+k*a for r, a in enumerate(levels))
    v = [0]*k
    for j, a in enumerate(y):
        v[j*q % k] = a-j*q
    assert sum(v) == 0 and len({(i+a) % k for i, a in enumerate(v)}) == k
    assert step(v, q)[0] == v
    return v


def main():
    rng = Random(517)
    audit = dict(status='passed', scope='finite checks of note517; not an extrapolation proof')
    roots = digit_covers = residues = aperies = incidence = 0
    for value in range(2, 1002):
        for t in (1, 2, 3, 4, 8, 16):
            m = ceil_root(value, t)
            assert (m-1)**t < value <= m**t
            roots += 1
    for h in list(range(16, 81)) + [97, 128, 200, 257]:
        for t in (1, 2, 3, 4, 8):
            basis = offset_basis(h, t)
            assert basis['status'] == 'EXACT_DIGIT_BASIS'
            for value in range(2*h):
                terms = digit_representation(value, basis)
                assert sum(terms) == value and all(b in basis['offsets'] for b in terms)
                digit_covers += 1
            G = odd_band(h); J = anchors(h); multiplicity = {g: 0 for g in G}
            assert len(G) <= 3*len(J)
            for q in J:
                w = connector(h, t, q)
                assert w['word'][0] == q and len(set(w['word'])) == len(w['word'])
                for g in w['word']:
                    multiplicity[g] += 1
                result = exact_apery(w['word'])
                assert result['status'] == 'EXACT_APERY'
                assert result['conductor'] <= w['parameters']['conductor_upper']
                aperies += 1
                if q in (J[0], J[len(J)//2], J[-1]):
                    for r in range(q):
                        witness = residue_witness(r, w)
                        assert all(g in w['word'] for g in witness['gaps'])
                        assert witness['value'] % q == r
                        assert result['values'][r] <= witness['value']
                        assert len(witness['gaps']) <= t+23
                        residues += 1
            assert max(multiplicity.values()) <= len(basis['offsets'])
            incidence += 1
    audit.update(integerRootChecks=roots, exactDigitCovers=digit_covers,
                 explicitResidueWitnesses=residues, independentAperyCertificates=aperies,
                 exactAnchorIncidenceCases=incidence)

    # Small-band case has a genuinely acquired coprime first pair.
    small = 0
    for h in range(3, 16):
        for t in (1, 2, 3, 8):
            w = connector(h, t)
            assert w['word'] == odd_band(h)
            a = exact_apery(w['word'])
            assert a['status'] == 'EXACT_APERY'
            assert a['conductor'] <= 17*h < w['parameters']['conductor_upper']
            assert w['parameters']['delta'] <= F(1, len(w['word']))
            small += 1
    audit['smallBandAcquiredClosureChecks'] = small

    # Exhaustive binary INPUT, direct chain-pair enumeration vs count formula.
    binary_pairs = binary_drift = 0
    for n in range(2, 12):
        for x in product((0, 1), repeat=n):
            for g in range(1, n+1):
                data = binary_inventory(x, g)
                direct = sum(x[i] > x[j] for i in range(n) for j in range(i+1, n) if (j-i) % g == 0)
                out, W, C, B = ordinary_word(x, (g,))
                assert W == direct == data['inversions']
                assert data['post_moment'] == binary_inventory(out, 1)['moment']
                binary_pairs += 1
            for h in range(3, n//2+1):
                moment = binary_inventory(x, 1)['moment']
                gain = sum(g*binary_inventory(x, g)['inversions'] for g in odd_band(h))
                for t in (1, 2, 3):
                    assert F(gain, len(odd_band(h))) >= binary_lower_bound(moment, h, t)
                    binary_drift += 1
    audit['exhaustiveBinaryCountAndLiteralIdentities'] = binary_pairs
    audit['exhaustiveBinaryBandDriftChecks'] = binary_drift

    # All-period actual affine histories, including non-dyadic and shared gcd.
    periodic = inventory = monotone = bridges = closures = 0
    for k in (2, 3, 4, 5, 7, 8, 12, 16, 24, 32):
        for h in (3, 4, 8, 16, 24, 40):
            for t in (1, 2, 3):
                c = drift_parameters(h, t)['conductor_upper']
                p = rng.sample(range(k), k)
                lifts = [rng.randrange(-3*c//k-2, 3*c//k+3) for _ in range(k-1)]
                lifts.append(-sum(lifts))
                v = [p[i]+k*lifts[i]-i for i in range(k)]
                start = P(v); G = odd_band(h); drops = {}
                for g in G:
                    out, W, span = step(v, g)
                    drop = start-P(out)
                    assert drop == 2*g*positive_span_sum(v, g) == 2*g*span
                    drops[g] = drop; inventory += 1
                gain = F(sum(drops.values()), len(G))
                bound = energy_lower_bound(start, k, h, t)
                assert gain >= bound['gain_lower']
                periodic += 1
                choices = anchors(h)
                q = choices[len(choices)//2] if choices else None
                word = connector(h, t, q)
                state = v[:]; energy_used = 0
                for j, g in enumerate(word['word']):
                    before = P(state)
                    new, W, span = step(state, g)
                    for d in G:
                        after_probe = step(new, d)[0]
                        assert P(new)-P(after_probe) <= drops[d]
                        monotone += 1
                    energy_used += before-P(new); state = new
                    for held in word['word'][:j+1]:
                        assert step(state, held)[1] == 0
                a = exact_apery(word['word'])
                assert max(map(abs, state)) <= max(0, a['conductor']-1)
                assert P(state) <= k*(c-1)**2
                assert energy_used <= sum(drops[g] for g in word['word'])
                closures += 1
                # Literal ordinary block and its repeated rank-separated model.
                x = tuple(rng.sample(range(k), k)); vv = [a-i for i, a in enumerate(x)]
                for g in word['word']:
                    x, W, C, B = ordinary_word(x, (g,))
                    vv, fee, _ = step(vv, g)
                    assert x == tuple(i+a for i, a in enumerate(vv)) and W == fee
                    bridges += 1
    audit.update(allPeriodExactBandMeans=periodic, independentAffineInventoryIdentities=inventory,
                 affineCommonInventoryMonotonicity=monotone, exactAcquiredAffineClosures=closures,
                 independentOrdinaryPeriodicPassBridges=bridges)

    # Ordinary ALL-input connector, actual paid prefix + all scans and comparisons.
    ordinary = paid = strict = 0
    demos = []
    for n, h, t in ((512, 16, 1), (512, 16, 3), (1024, 24, 2),
                     (2048, 32, 3), (4096, 16, 3), (4096, 32, 3)):
        for mode in range(3):
            raw = tuple(range(n-1, -1, -1)) if mode < 2 else tuple(rng.sample(range(n), n))
            prefix = (n//2,) if mode == 1 else ()
            x, PW, PC, PB = ordinary_word(raw, prefix)
            start = Q(x); G = odd_band(h)
            drops = []
            for g in G:
                out, W, C, B = ordinary_word(x, (g,))
                assert (out, W, C, B) == literal(x, (g,))
                drops.append(start-Q(out))
            mean = F(sum(drops), len(G))
            bound = energy_lower_bound(start, n, h, t)
            assert mean >= bound['gain_lower']
            if bound['gain_lower'] > 0:
                strict += 1
            q = anchors(h)[-1]
            word = connector(h, t, q)
            out, W, C, B = ordinary_word(x, word['word'])
            allout = ordinary_word(raw, prefix+word['word'])
            assert allout == (out, PW+W, PC+C, PB+B)
            a = exact_apery(word['word'])
            assert max_inversion_span(out) < max(1, a['conductor'])
            assert Q(out) <= n*(word['parameters']['conductor_upper']-1)**2
            fees = connector_move_upper(start, n, word)
            assert W <= fees['moves_upper'] and W+C+B <= fees['total_upper']
            if prefix:
                paid += 1
            ordinary += 1
            if n == 4096 and h == 16 and mode == 1:
                demos.append(dict(n=n, h=h, degree=t, Q=start,
                                  meanDrop=str(mean), provedLower=str(bound['gain_lower']),
                                  paidPrefixTotal=PW+PC+PB, connectorMoves=W,
                                  connectorComparisons=C, connectorScans=B,
                                  exactConductor=a['conductor']))
    audit.update(ordinaryPaidConnectorHistories=ordinary, genuinelyPaidPrefixCases=paid,
                 strictPositiveOrdinaryDriftCases=strict, positiveSameHistoryDemos=demos)

    # Nontrivial low-temperature source already sorted at ONE sampled color.
    lowtemp = 0
    for k, h in ((1024, 16), (2048, 32)):
        g0 = odd_band(h)[0]
        v = extreme_sorted(k, g0); start = P(v)
        drops = [start-P(step(v, g)[0]) for g in odd_band(h)]
        assert drops[0] == 0
        bound = energy_lower_bound(start, k, h, 3)
        assert bound['gain_lower'] > 0 and F(sum(drops), len(drops)) >= bound['gain_lower']
        lowtemp += 1
    audit['strictLowTemperatureHeldColorSources'] = lowtemp

    # A real binary source with large moment; every term is the SAME LOW mask.
    binary_positive = 0
    for h in (3, 8, 16, 32, 64):
        n = 256*h; x = (1,)*(n//2)+(0,)*(n-n//2)
        M = binary_inventory(x, 1)['moment']
        mean = F(sum(g*binary_inventory(x, g)['inversions'] for g in odd_band(h)), len(odd_band(h)))
        for t in (1, 2, 3):
            lower = binary_lower_bound(M, h, t)
            assert lower > 0 and mean >= lower
            binary_positive += 1
    audit['strictPositiveSameMaskBinaryDriftCases'] = binary_positive

    # Fixed-law maximum over degree choices and explicit logarithmic case.
    logarithmic = 0
    for h in range(3, 2003):
        t = (2*h-1).bit_length()
        p = drift_parameters(h, t)
        assert p['radix'] == 2 and p['basis_size_upper'] == t+2
        assert p['delta'] == F(1, 3*(t+2))
        assert p['delta'] * p['conductor_upper']**2 == F(4*(t+25)**2*h*h, 3*(t+2))
        logarithmic += 1
    audit['exactPeriodIndependentLogDriftParameters'] = logarithmic

    # Sparse proof construction must not allocate the enormous dense band.
    huge_h = 10**100
    huge_t = (2*huge_h-1).bit_length()
    huge = connector(huge_h, huge_t)
    assert huge['status'] == 'PROVED_CONNECTOR'
    assert len(huge['word']) <= huge_t+2
    for residue in (0, 1, huge['anchor']//2, huge['anchor']-1):
        witness = residue_witness(residue, huge)
        assert sum(witness['gaps']) == witness['value']
    audit['hugeSparseConstructorWithoutDenseAllocation'] = 1

    unknown = 0
    result = offset_basis(10**100, 1, max_basis=100)
    assert result['status'] == 'UNKNOWN' and result['offsets'] is None; unknown += 1
    result = connector(10**100, 1, max_basis=100)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = exact_apery((10**100+1, 10**100+3), state_limit=100)
    assert result['status'] == 'UNKNOWN' and result['values'] is None; unknown += 1
    audit['actualResourceUnknownBranches'] = unknown

    Path('scratch-root-dense-band-digit-drift-audit.json').write_text(
        json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == '__main__':
    main()
