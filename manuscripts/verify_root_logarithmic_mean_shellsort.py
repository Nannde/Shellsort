"""Exact all-N parameters, literal production boundary and finite mean selection.

Small supplied supports are labelled calibration, not the whole production
support at large N. No old frozen verifier is run or audit overwritten.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json
from scratch_root_logarithmic_mean_shellsort import (
    STOP, ENERGY_MULTIPLIER, FEE_MULTIPLIER, temperature_plan, sample_word,
    parameter_certificate, exact_mean, finite_selector, small_support,
)
from scratch_root_binary_large_sieve_drift import constant_certificate, NUMERIC_NOISE
from scratch_root_uniform_annealed_word_constructor import ordinary_word
from scratch_root_fixed_annealed_input_schedule import literal


def energy(x):
    return sum((a-i)**2 for i, a in enumerate(x))


def main():
    rng = Random(519)
    audit = dict(status='passed', scope='finite checks; full all-N argument in notes518/519')
    cert518 = constant_certificate()
    ratio = F(8191, 8192)
    assert ENERGY_MULTIPLIER*(ratio*ratio-(1-F(1, 1024))) >= NUMERIC_NOISE
    audit['independentExactAnnealingInvariant'] = True

    parameters = transitions = 0
    for n in list(range(1, 1001))+[2*STOP-1, 2*STOP, 2*STOP+1, 2*STOP+2, 2*STOP+3]:
        c = parameter_certificate(n)
        assert c['status'] == 'PROVED_ALL_N_PARAMETER_CERTIFICATE'
        h = (n-1)//2
        if h >= STOP:
            assert n*(n-1)**2 <= ENERGY_MULTIPLIER*n*h*h
        parameters += 1
    for h in list(range(STOP, STOP+10001))+[(1 << b)+a for b in (32, 64, 128, 256) for a in (-1, 0, 1)]:
        next_h = (8191*h+8191)//8192
        assert ratio*h <= next_h <= F(16383, 16384)*h < h
        assert (1-F(1, 1024))*ENERGY_MULTIPLIER*h*h+NUMERIC_NOISE*h*h <= ENERGY_MULTIPLIER*next_h*next_h
        transitions += 1
    audit.update(allNScalarParameterCases=parameters, exactCeilEnergyTransitions=transitions)

    # True production word construction at large integer sizes; no huge INPUT.
    huge = []
    for b in (16, 24, 32, 48, 64):
        n = (1 << b)+1
        result = sample_word(n, source=lambda width: 0)
        assert result['status'] == 'PRE_INPUT_RANDOM_WORD_LAW'
        assert result['mode'] == 'ANNEAL'
        assert result['passes'] <= (1 << 14)*n.bit_length()+1
        assert all(1 <= g < n for g in result['word']) and result['word'][-1] == 1
        assert result['random_bits'] <= result['expected_random_bits_upper']
        assert result['temperatures'][-1] < 2*STOP
        # The actual mandatory scans are already Theta(n log n) in this family.
        scans = sum(n-g for g in result['word'])
        assert scans > 0 and scans <= n*result['passes']
        huge.append(dict(sizeBits=b, passes=result['passes'], high=len(result['temperatures']),
                         randomBits=result['random_bits'], scans=str(scans)))
    audit['largeActualWordConstructors'] = huge

    # At N=2H+1, the actual production distribution has exactly ONE high gap,
    # and its rejection range is a power of two. Enumerate its entire support.
    support_gaps = set()
    n = 2*STOP+1
    for draw in range(STOP//2):
        widths = []
        def source(width, draw=draw):
            widths.append(width); return draw
        result = sample_word(n, source=source)
        assert result['passes'] == 2 and widths == [13]
        assert result['word'] == (STOP+1+2*draw, 1)
        support_gaps.add(result['word'][0])
    assert support_gaps == set(range(STOP+1, 2*STOP, 2))
    audit['exactProductionBoundarySupportAtoms'] = len(support_gaps)

    # Literal ordinary complete insertion at the real high-phase boundary.
    # Near-ordered inputs keep this implementation check affordable; the
    # mathematical upper is not inferred from their small costs.
    production = 0
    for n in (2*STOP, 2*STOP+1, 2*STOP+3, 33000):
        result = sample_word(n, rng.getrandbits)
        for mode in range(3):
            x = list(range(n))
            if mode == 1:
                for i in range(0, min(n-1, 100), 2):
                    x[i], x[i+1] = x[i+1], x[i]
            elif mode == 2:
                chunk = x[-100:]; rng.shuffle(chunk); x[-100:] = chunk
            out = ordinary_word(x, result['word'])
            assert out == literal(x, result['word'])
            assert out[0] == tuple(range(n))
            W, C, B = out[1:]
            assert W <= C <= W+B and C >= B
            assert W+C+B <= result['deterministic_total_upper']
            assert W+C+B <= result['per_fixed_input_word_mean_total_upper']
            production += 1
    audit['literalProductionAllNBoundaryHistories'] = production

    # Finite exact ORIGINAL INPUT minimization and Fubini. Provided support
    # is explicit; cannot masquerade as the enormous asymptotic full support.
    fixed = originals = histories = 0
    meanrows = []
    for n, ts in ((1, ()), (4, ()), (6, (3,)), (6, (3, 3)), (7, (3,)), (8, (3, 4))):
        supp = small_support(n, ts)
        words = supp['words']
        chosen = finite_selector(n, words)
        assert chosen['status'] == 'EXACT_PROVIDED_SUPPORT_SELECTOR'
        assert chosen['mean'] <= chosen['word_average']
        sums = {w: 0 for w in words}
        fubini = 0
        for x in permutations(range(n)):
            wordfees = []
            for w in words:
                out = ordinary_word(x, w)
                assert out == literal(x, w) and out[0] == tuple(range(n))
                W, C, B = out[1:]
                assert W <= C <= W+B and C >= B
                fee = W+C+B
                sums[w] += fee; wordfees.append(fee); histories += 1
            fubini += F(sum(wordfees), len(words)); originals += 1
        from math import factorial
        means = {w: F(total, factorial(n)) for w, total in sums.items()}
        assert chosen['mean'] == min(means.values())
        assert chosen['word'] == min(w for w, v in means.items() if v == chosen['mean'])
        assert F(fubini, factorial(n)) == chosen['word_average']
        meanrows.append(dict(n=n, temperatures=ts, support=len(words),
                             selectedWord=chosen['word'], originalMean=str(chosen['mean']),
                             jointWordInputMean=str(chosen['word_average'])))
        fixed += 1
    audit.update(exactFiniteFixedWordSelections=fixed, independentOriginalInputEnumerations=originals,
                 independentProvidedSupportHistories=histories, finiteMeanRows=meanrows)

    # Resource boundaries genuinely return UNKNOWN and never leak a partial word.
    unknown = 0
    result = sample_word((1 << 64)+1, max_passes=0)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = sample_word(2*STOP+3, source=lambda width: (1 << width)-1, draw_limit=1)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = finite_selector(64, ((1,),), max_inputs=10)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = finite_selector(4, ((1,),), max_words=0)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = small_support(8, (3, 3, 3, 3), word_limit=1)
    assert result['status'] == 'UNKNOWN' and result['words'] is None; unknown += 1
    audit['actualUnknownBranches'] = unknown

    Path('scratch-root-logarithmic-mean-shellsort-audit.json').write_text(
        json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == '__main__':
    main()
