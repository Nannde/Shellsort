"""New531 exact chain extrema and common original-input acquisition audit."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations, combinations_with_replacement
from math import isqrt, prod
from random import Random
import json
from scratch_root_crt_paid_acquisition import (
    sorted_chain_inversion_max, sorted_pass_upper, cyclic_block_inversions,
    paid_acquisition_bound, crt_acquisition_witness,
)
from scratch_root_crt_tensor_rank_budget import paid_sorting_word_bound


def ordinary(x, word):
    x = list(x); W = C = B = 0
    stages = []
    for g in word:
        w = c = b = 0
        for i in range(g, len(x)):
            b += 1
            v = x[i]; j = i
            while j >= g:
                c += 1
                if x[j-g] < v:
                    break
                x[j] = x[j-g]; j -= g; w += 1
            x[j] = v
        W += w; C += c; B += b
        stages.append((w, c, b))
    return tuple(x), W, C, B, tuple(stages)


def inv(x):
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i+1, len(x)))


def held(x, gap):
    return all(x[i] < x[i+gap] for i in range(len(x)-gap))


def attain_sorted_chain(n, m):
    x = [None]*n
    key = 0
    for r in range(min(n, m)-1, -1, -1):
        for site in range(r, n, m):
            x[site] = key; key += 1
    assert key == n
    return tuple(x)


def main():
    rng = Random(531)
    out = dict(status='passed')
    binary_merges = pair_extrema = 0
    for B in range(0, 8):
        for A in (B, B+1):
            if A == 0:
                continue
            maximum = 0
            for z in combinations_with_replacement(range(B+1), A):
                fee = sum(abs(v-i) for i, v in enumerate(z))
                assert fee <= B*(B+1)//2
                maximum = max(maximum, fee)
                binary_merges += 1
            assert maximum == B*(B+1)//2
            pair_extrema += 1
    out.update(independentTwoChainMergeWords=binary_merges,
               exactTwoChainExtrema=pair_extrema)
    original = chain_entries = chain_tables = 0
    for n in range(1, 9):
        maximum = [0]*(n+2)
        for x in permutations(range(n)):
            original += 1
            w = inv(x)
            for m in range(1, n+2):
                if held(x, m):
                    bound = sorted_chain_inversion_max(n, m)
                    assert w <= bound
                    maximum[m] = max(maximum[m], w)
                    chain_entries += 1
        for m in range(1, n+2):
            assert maximum[m] == sorted_chain_inversion_max(n, m)
            chain_tables += 1
    out.update(exhaustiveOriginalPermutations=original,
               admissibleSortedChainInputs=chain_entries,
               exactFullPermutationChainExtrema=chain_tables)
    explicit = 0
    for n in range(0, 81):
        for m in range(1, 24):
            x = attain_sorted_chain(n, m)
            assert held(x, m) and inv(x) == sorted_chain_inversion_max(n, m)
            explicit += 1
    out['explicitCommonResidueChainAttainers'] = explicit
    cyclic = asymptotic = 0
    for m in range(1, 14):
        for c in range(m):
            for L in range(0, 3*m+7):
                labels = tuple((c+j) % m for j in range(L))
                J = cyclic_block_inversions(m, c, L)
                assert J == inv(labels)
                Fm = sorted_chain_inversion_max(L, m)
                assert 0 <= Fm-J <= F((m-1)*L, 2)
                cyclic += 1
    for _ in range(2500):
        m = rng.randrange(1, 10000)
        L = rng.randrange(0, 10**12)
        assert abs(F(sorted_chain_inversion_max(L, m))-F(m-1, 4*m)*L*L) <= 2*m*L
        asymptotic += 1
    out.update(exactCyclicBlockWordCases=cyclic,
               uniformFiniteQuadraticExpansionCases=asymptotic)

    all_words = 0
    for n in range(1, 9):
        for x in permutations(range(n)):
            for ms in [(2,), (3,), (2,3)]:
                bound = paid_acquisition_bound(n, ms)
                y, W, C, B, stages = ordinary(x, bound['word'])
                assert y == tuple(range(n))
                prefix, pW, pC, pB, pStages = ordinary(x, bound['prefix'])
                assert pW <= bound['acquisition_move_upper']
                assert W <= bound['moves_upper'] and C <= bound['comparisons_upper']
                assert B == bound['scans'] and W+C+B <= bound['total_upper']
                old = paid_sorting_word_bound(n, ms)
                assert bound['acquisition_move_upper'] <= old['acquisition_move_upper']
                assert bound['moves_upper'] <= old['moves_upper']
                all_words += 1
    out['fullyPaidExhaustiveCompleteWordHistories'] = all_words

    families = [(2,), (3,), (4,), (6,), (2,3), (3,2), (2,5), (3,4),
                (4,9), (5,7), (2,3,5), (5,3,2), (3,4,5), (2,3,7),
                (2,3,5,7), (7,5,3,2)]
    witnesses = actual_stage_fees = nonmultiple = prefix_atom_checks = repeated = 0
    for ms in families:
        for n in (1, 2, 7, 23, 61, 101, 233, 500):
            witness = crt_acquisition_witness(n, ms)
            x = witness['input']; bound = witness['bound']; q = bound['q']
            assert tuple(sorted(x)) == tuple(range(n))
            cur, w, c, b, st = ordinary(x, (q,))
            assert cur == witness['after_first'] and w == witness['first_prediction']
            prefixW = w
            origins = [None]*n
            for site, key in enumerate(cur):
                origins[key] = site % q
            cumulative = 1
            for j, (h, m, prediction, upper) in enumerate(zip(
                    bound['generators'][1:], ms,
                    witness['stage_predictions'], bound['stage_move_uppers'])):
                cumulative *= m
                d = q//cumulative
                cur, W, C, B, st = ordinary(cur, (h,))
                assert W == prediction <= upper
                # No preceding key left the still-unmerged residue atoms.
                assert all((site-origins[key]) % d == 0 for site, key in enumerate(cur))
                assert held(cur, q)
                prefix_atom_checks += n
                prefixW += W
                actual_stage_fees += 1
            assert prefixW == witness['prediction']
            assert 0 <= bound['acquisition_move_upper']-prefixW <= bound['prefix_joint_loss_upper']
            y, W, C, B, stages = ordinary(x, bound['word'])
            assert y == tuple(range(n))
            assert bound['moves_lower'] <= W <= bound['moves_upper']
            assert bound['comparisons_lower'] <= C <= bound['comparisons_upper']
            assert bound['total_lower'] <= W+C+B <= bound['total_upper']
            assert abs(bound['acquisition_move_upper']-bound['quadratic_move_coefficient']*n*n) <= bound['acquisition_expansion_error']
            if n > q:
                repeats = tuple(g for g in bound['generators'] if g < n)
                extra = sum(n-g for g in repeats)
                word2 = bound['prefix']+repeats+(1,)
                z, w2, c2, b2, st2 = ordinary(x, word2)
                assert z == y and w2 == W and c2 == C+extra and b2 == B+extra
                repeated += 1
            witnesses += 1
            nonmultiple += n % q != 0
    out.update(commonOrdinaryOriginalWitnesses=witnesses,
               literalSameHistoryAcquisitionFees=actual_stage_fees,
               nonmultipleWitnessLengths=nonmultiple,
               actualRemainingAtomMembershipChecks=prefix_atom_checks,
               fullyPaidRedundantRepeatHistories=repeated)

    orders = 0
    reference = None
    for ms in permutations((2,3,5,7)):
        bound = paid_acquisition_bound(503, ms)
        witness = crt_acquisition_witness(503, ms)
        current = (bound['quadratic_move_coefficient'],
                   bound['acquisition_move_upper'], witness['prediction'])
        if reference is None:
            reference = current
        assert current == reference
        orders += 1
    out['allRadixOrderCommonWitnessComparisons'] = orders
    # All 730-bit q constraints remain scalar; the ordinary witness expands N only.
    primes = []; p = 2
    while len(primes) < 100:
        if all(p % d for d in range(2, isqrt(p)+1)):
            primes.append(p)
        p += 1
    huge = 0
    for n in (1, 100, 2**100, 2**1000):
        bound = paid_acquisition_bound(n, primes)
        assert bound['moves_lower'] <= bound['moves_upper']
        assert bound['total_lower'] <= bound['total_upper']
        huge += 1
    small = crt_acquisition_witness(100, primes)
    assert small['prediction'] == 0 and len(small['input']) == 100
    y, W, C, B, st = ordinary(small['input'], small['bound']['word'])
    assert y == tuple(range(100)) and W <= small['bound']['moves_upper']
    out.update(hugeScalarAllNBounds=huge,
               largestScalarModulusBitLength=prod(primes).bit_length(),
               hugeModulusFiniteWitnessWithoutQArray=1)
    unknowns = [crt_acquisition_witness(100, (2,3), max_size=3),
                crt_acquisition_witness(100, (2,3), max_work=1)]
    assert all(u['status'] == 'UNKNOWN' and u['input'] is None and u['prediction'] is None for u in unknowns)
    out['unknownWithoutPartialWitnesses'] = len(unknowns)
    rejects = 0
    for thunk in [lambda: sorted_chain_inversion_max(-1, 2),
                  lambda: sorted_chain_inversion_max(10, 0),
                  lambda: cyclic_block_inversions(3, 3, 10),
                  lambda: paid_acquisition_bound(0, (2,3)),
                  lambda: paid_acquisition_bound(100, (2,4))]:
        try:
            thunk()
        except ValueError:
            rejects += 1
    assert rejects == 5
    out['invalidClaimsRejected'] = rejects
    Path('scratch-root-crt-paid-acquisition-audit.json').write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
