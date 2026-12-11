"""Independent finite INPUT, exact word support, PAC integration and boundaries.

This writes only the NEW 516 audit. Frozen old verifiers are not run.
All-size mathematical claims are proved in the note, not extrapolated here.
"""
from pathlib import Path
from itertools import permutations
from math import factorial, isqrt
from random import Random
from fractions import Fraction as F
import json
from scratch_root_uniform_annealed_word_constructor import (
    Bits, WorkLimit, local_merger, cap_chain, sample_word, ordinary_word,
    uniform_permutation, tournament_parameters, bounded_tournament, learn_fixed_word,
)
from scratch_root_fixed_annealed_input_schedule import literal, merger_certificate
from scratch_root_periodic_odd_gap_annealing import pratt_below
from scratch_root_fast_affine_pass import step


def main():
    rng = Random(516)
    audit = dict(status='passed', scope='finite implementation checks; all-size proof in note516')

    # Exact rejection law: condition a width-bit string on acceptance.
    ranges = 0
    for count in range(1, 257):
        width = (count - 1).bit_length()
        accepted = [x for x in range(1 << width) if x < count]
        assert accepted == list(range(count))
        assert all(F(1, 1 << width) / F(count, 1 << width) == F(1, count) for _ in accepted)
        assert count == 1 or F(count, 1 << width) > F(1, 2)
        ranges += 1
    values = iter((7, 6, 5, 4))
    bits = Bits(lambda width: next(values))
    assert bits.below(5) == 4 and bits.draws == 4 and bits.bits == 12
    assert Bits(lambda width: (_ for _ in ()).throw(AssertionError())).below(1) == 0
    audit['exactRejectionRanges'] = ranges
    audit['forcedRejectionTraceChecks'] = 2

    # Exact Fisher-Yates support, not an empirical frequency test.
    supports = 0
    for n in range(1, 8):
        outputs = set()

        def rec(i, xs):
            if i < 1:
                outputs.add(tuple(xs)); return
            for j in range(i + 1):
                ys = list(xs); ys[i], ys[j] = ys[j], ys[i]
                rec(i - 1, ys)

        rec(n - 1, list(range(n)))
        assert outputs == set(permutations(range(n)))
        assert len(outputs) == factorial(n)
        supports += len(outputs)
    audit['exactPermutationSupportPaths'] = supports

    # Complete original-input averages of production BASE words, all fees paid.
    originals = base_passes = 0
    means = []
    for n in range(1, 9):
        result = sample_word(n, rng.getrandbits)
        assert result['status'] == 'UNIFORM_WORD_LAW' and not result['rows']
        total = 0
        for x in permutations(range(n)):
            got = ordinary_word(x, result['word'])
            assert got == literal(x, result['word'])
            assert got[0] == tuple(range(n))
            fee = sum(got[1:])
            assert fee <= result['deterministic_total_upper']
            assert fee <= result['word_input_mean_total_upper']
            total += fee; originals += 1
            y = x
            for g in result['word']:
                y, W, C, B = ordinary_word(y, (g,))
                assert W <= n // 2 and W + C + B <= 3 * n
                base_passes += 1
        means.append(dict(n=n, totalMean=str(F(total, factorial(n)))))
    audit['exhaustiveOriginalInputs'] = originals
    audit['basePrattPassBudgetChecks'] = base_passes
    audit['exactOriginalMeans'] = means

    # A small cap with EXACTLY ONE high random gap: all 64 support atoms.
    support = []
    local = 0
    for draw in range(64):
        widths = []
        def source(width, draw=draw):
            widths.append(width); return draw
        word, L, P = local_merger(258, 8, Bits(source))
        assert L == 1 and widths == [6] and word[0] == 129 + 2 * draw
        assert word[1:] == pratt_below(258)
        support.append(word); local += 1
    assert len(set(support)) == 64
    period_checks = 0
    for _ in range(12):
        p = rng.sample(range(8), 8)
        lifts = [rng.randrange(-5, 6) for _ in range(7)]
        lifts.append(-sum(lifts))
        v = [p[i] + 8 * lifts[i] - i for i in range(8)]
        assert sum(v) == 0 and max(map(abs, v)) <= 2 * 258
        whole = 0
        for word in support:
            y = v[:]; W = 0
            for g in word:
                y, fee, _ = step(y, g)
                W += fee
            assert y == [0] * 8
            whole += W; period_checks += 1
        assert F(whole, 64) <= 16 * 8 + 4 * P
    audit['exactLocalWordSupportAtoms'] = local
    audit['exactPeriodicWholeWordSupportReplays'] = period_checks

    # Calibration is labelled; never claims the growing-k transfer outside 494.
    calibrations = 0
    for n in (257, 258, 300, 511, 512, 513, 900, 1025, 1500):
        for seed in range(3):
            result = sample_word(n, Random(seed).getrandbits, base_bits=8)
            assert result['status'] == 'CALIBRATION_ONLY'
            assert result['word_input_mean_total_upper'] is None
            for m in (n, n - 1):
                for x in (tuple(range(m)), tuple(range(m - 1, -1, -1)), tuple(rng.sample(range(m), m))):
                    out = ordinary_word(x, result['word'])
                    assert out == literal(x, result['word'])
                    assert out[0] == tuple(range(m))
                    assert sum(out[1:]) <= n * (n - 1) + 2 * n * len(result['word'])
                    calibrations += 1
    audit['literalCapAndCapMinusOneHistories'] = calibrations

    # Actual large constructor (no enormous INPUT allocation), old numerical
    # certificate called as a read-only function; its old verifier is not run.
    large = caps = 0
    large_rows = []
    for b in (256, 257, 300, 400, 512):
        n = (1 << b) + 1
        result = sample_word(n, lambda width: 0)
        assert result['status'] == 'UNIFORM_WORD_LAW'
        assert all(1 <= g < n for g in result['word']) and result['word'][-1] == 1
        S = isqrt((n - 1).bit_length() - 1)
        assert result['passes'] <= 33000 + 133 * (S + 2) ** 3
        assert result['random_bits'] <= result['expected_random_bits_upper']
        for row in result['rows']:
            old = merger_certificate(row['cap'])
            assert old['status'] == 'PROVED_FIXED_WORD_MEAN_UPPER'
            assert old['k'] == row['period']
            assert (old['high_passes'], old['cleanup_passes']) == (row['high'], row['cleanup'])
            assert 258 * row['high'] + 10 * row['cleanup'] + 2 <= 33400 * (row['b'] + 1)
            caps += 1
        large_rows.append(dict(bits=b, passes=result['passes'], caps=len(result['rows'])))
        large += 1
    audit['largeAllNParameterCases'] = large
    audit['largePaidRankTransferCaps'] = caps
    audit['largeConstructorRows'] = large_rows

    # Staircase and bit-work sums, integer checks independent of the builder.
    staircases = 0
    for b0 in range(257, 10258):
        b = b0; mass = squaremass = 0; seen = {}
        while b >= 256:
            s = isqrt(b); seen[s] = seen.get(s, 0) + 1
            mass += b + 1; squaremass += (b + 1) ** 2
            b -= s
        S = isqrt(b0)
        assert max(seen.values()) <= 3
        assert mass <= (S + 2) ** 3
        assert squaremass <= 3 * (S + 2) ** 5
        staircases += 1
    audit['exactStaircaseAndBitWorkCases'] = staircases

    # Exact finite probability of selecting the BAD oracle, including a real
    # rare all-training-ties failure event. No Monte Carlo success claim.
    # Good fee=16*1_{x=0}, bad fee=16*1_{x<32}, X uniform 0..63.
    # Candidate BAD prob 1/16: law mean =47/64 < U=1; bad mean8>4U.
    probability_checks = 0
    for q in (2, 3, 7, 20, 100):
        par = tournament_parameters(16, 1, q)
        r, m = par['candidates'], par['samples']
        bad = F(1, 16)
        exact_failure = bad ** r + bad * (1 - bad ** (r - 1)) * F(33, 64) ** m
        assert exact_failure > bad ** r
        assert exact_failure <= F(1, q)
        assert r * m <= r * 16 * (16 * par['log_bound'] + 1)
        probability_checks += 1
    audit['exactFiniteTrainingProbabilityIntegrals'] = probability_checks

    # Literal tournament protocol, shared input tests and non-certificate label.
    candidates = iter((1, 0))
    got = bounded_tournament(lambda: next(candidates), lambda: rng.randrange(64),
                             lambda w, x: 16 * (x < 32 if w else x == 0),
                             16, 1, 2)
    assert got['selected'] == 0 and got['status'] == 'CONDITIONAL_PAC_SELECTION'
    assert got['evaluations'] == got['parameters']['candidates'] * got['parameters']['samples']
    candidates = iter((1, 0))
    ties = bounded_tournament(lambda: next(candidates), lambda: 0,
                              lambda w, x: 16, 16, 1, 2)
    assert ties['selected'] == 1 and not ties['below_threshold']
    assert 'not an exact certificate' in ties['scope']
    audit['literalTournamentProtocols'] = 2

    # Real fixed Shellsort word, direct deterministic BASE certificate.
    learned = 0
    for n in range(1, 33):
        result = learn_fixed_word(n, source=rng.getrandbits)
        assert result['status'] == 'DETERMINISTIC_MEAN_UPPER'
        assert result['failure_probability_upper'] == 0
        for _ in range(3):
            out, W, C, B = ordinary_word(rng.sample(range(n), n), result['word'])
            assert out == tuple(range(n)) and W + C + B <= result['mean_upper']
            learned += 1
    audit['actualFixedWordDeterministicCertificates'] = learned

    # UNKNOWN genuinely exercised, before evaluations; no partial result leaks.
    unknown = 0
    result = sample_word(20, rng.getrandbits, max_passes=0)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = sample_word((1 << 256) + 1, lambda width: (1 << width) - 1, draw_limit=0)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = bounded_tournament(lambda: (_ for _ in ()).throw(AssertionError()),
                                 lambda: (_ for _ in ()).throw(AssertionError()),
                                 lambda w, x: 0, 16, 1, 2, max_evaluations=0)
    assert result['status'] == 'UNKNOWN' and result['selected'] is None; unknown += 1
    result = learn_fixed_word((1 << 300) + 1, source=lambda width: 0, max_evaluations=0)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    audit['actualUnknownBudgetBranches'] = unknown

    # Exact countable-union finite partial sums, not independence of successes.
    unions = 0
    for Q in (2, 7, 100):
        for N in (1, 2, 5, 50, 500):
            got = sum((F(1, Q * n * (n + 1)) for n in range(1, N + 1)), F(0))
            assert got == F(N, Q * (N + 1)) < F(1, Q)
            unions += 1
    audit['exactAllNUnionPartialSums'] = unions

    Path('scratch-root-uniform-annealed-word-constructor-audit.json').write_text(
        json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == '__main__':
    main()
