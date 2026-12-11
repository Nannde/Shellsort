"""New whole-word moments and exact common-family certificates.

All-size moment claims follow from the note's conditional inequalities;
finite calibration supports remain explicitly separate from production.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json
from scratch_root_whole_word_moment_risk import (
    original_eighth_certificate, risk_parameters, sample_risk_word,
    family_parameters, check_family, search_family, construct_family_word,
    cover_certificate, COST, NOISE, ENERGY, DELTA,
)
from scratch_root_logarithmic_mean_shellsort import sample_word as original_word, small_support
from scratch_root_uniform_annealed_word_constructor import ordinary_word
from scratch_root_coherent_word_grammar_potential import distance


def main():
    rng = Random(520)
    audit = dict(status='passed', scope='finite whole-word moments and exact family checks; all-size proof in note520')
    eighth = original_eighth_certificate()
    assert eighth['status'] == 'PROVED_SAME_519_LAW_EIGHTH_MOMENT'
    audit['sameLawEighthMomentExactMargins'] = [str(v) for v in eighth['margins']]

    # The elementary conditional inequality, independently on every possible
    # output of a bounded scalar state; it uses no INPUT independence.
    scalars = 0
    for Q in range(0, 41):
        for y in range(Q+1):
            for s in range(1, 11):
                assert y**s <= Q**(s-1)*y
                scalars += 1
    audit['exactConditionalMomentScalarCases'] = scalars

    bernoulli = base = 0
    for q in list(range(1, 65))+[128, 256, 1024]:
        p = risk_parameters(2**32+1, q)
        alpha = F(p['denominator']-1, p['denominator'])
        choices = range(1, q+1) if q <= 64 else (1, q//2, q)
        for s in choices:
            assert alpha**(2*s) >= 1-F(2*s, p['denominator'])
            assert alpha**(2*s) >= 1-DELTA+F(NOISE, ENERGY)
            bernoulli += 1
        for n in (2, 7, 32768*q-1, 32768*q, 32768*q+1):
            pp = risk_parameters(n, q)
            if n <= 32768*q:
                b = n.bit_length()
                assert b <= 16+(q.bit_length()-1)
                assert 3*(b+1) <= 52*q
                base += 1
            assert pp['total_Lp_upper'] == COST*q*n*n.bit_length()
    audit.update(exactBernoulliTowerCases=bernoulli, exactAllQBaseCases=base)

    # q=1 must produce exactly the OLD519 law, same support mapping and bits.
    same = 0
    for n in list(range(1, 65))+[32768, 32769, 32771, 33000, 65537]:
        new = sample_risk_word(n, 1, Random(520).getrandbits)
        old = original_word(n, Random(520).getrandbits)
        assert new['word'] == old['word']
        assert new['temperatures'] == old['temperatures']
        assert new['random_bits'] == old['random_bits']
        same += 1
    audit['exactQ1Same519WordLawCases'] = same

    # Real production support at a one-high-pass boundary for multiple q.
    boundaries = 0
    for q in (1, 2, 3, 4, 8, 16, 32):
        h = 16384*q; n = 2*h+1; count = h//2
        for index in (0, count//2, count-1):
            result = sample_risk_word(n, q, lambda width, index=index: index)
            assert result['status'] == 'PROVED_RISK_WORD_LAW'
            assert result['word'] == (h+1+2*index, 1)
            assert result['temperatures'] == (h,)
            boundaries += 1
    audit['exactTunableProductionBoundaryAtoms'] = boundaries

    constructors = []
    for q in (1, 2, 4, 8):
        n = (1 << 24)+1
        result = sample_risk_word(n, q, lambda width: 0)
        assert result['status'] == 'PROVED_RISK_WORD_LAW'
        assert len(result['word']) <= result['parameters']['passes_upper']
        assert result['random_bits'] <= result['expected_random_bits_upper']
        assert all(1 <= g < n for g in result['word']) and result['word'][-1] == 1
        constructors.append(dict(q=q, passes=len(result['word']), randomBits=result['random_bits']))
    audit['actualLargeTunableWordConstructors'] = constructors

    # Exact whole-word high moments on a finite supplied product support;
    # all ranks of each input and all fees refer to ONE actual word history.
    n = 6; support = small_support(n, (3, 3))['words']
    moments = 0; maximum_eighth = F(0)
    for x in permutations(range(n)):
        totals = []
        for w in support:
            out, W, C, B = ordinary_word(x, w)
            assert out == tuple(range(n)) and W <= C <= W+B and C >= B
            totals.append(W+C+B)
        for degree in (2, 4, 6, 8):
            value = F(sum(a**degree for a in totals), len(totals))
            assert value <= (2**57*n*n.bit_length())**degree
            if degree == 8:
                maximum_eighth = max(maximum_eighth, value)
            moments += 1
    audit['exactProvidedSupportWholeWordMoments'] = moments
    audit['providedSupportMaximumEighthMoment'] = str(maximum_eighth)

    # Shared WORD, arbitrary fixed INPUT prior. Correlated costs are retained.
    inputs = [tuple(range(5, -1, -1)), (3,4,5,0,1,2), (5,0,2,4,1,3)]
    weights = [F(1,2), F(1,3), F(1,6)]
    vectors = []
    for w in support:
        fees = [sum(ordinary_word(x, w)[1:]) for x in inputs]
        prior = sum((a*b for a,b in zip(weights, fees)), F(0))
        assert prior**8 <= sum((a*b**8 for a,b in zip(weights, fees)), F(0))
        vectors.append(fees)
    means = [F(sum(row[j] for row in vectors), len(vectors)) for j in range(3)]
    covariances = [F(sum(row[i]*row[j] for row in vectors), len(vectors))-means[i]*means[j]
                   for i in range(3) for j in range(i+1,3)]
    assert any(v != 0 for v in covariances)
    audit['exactSharedWordInputPriorCases'] = len(vectors)
    audit['nonzeroSharedWordCostCovariances'] = [str(v) for v in covariances]

    family = (tuple(range(7,-1,-1)), tuple(range(4,8))+tuple(range(4)), (7,0,2,4,1,3,6,5))
    draws = iter(((1,), (1,), (3,2,1)))
    verified = search_family(family, 55, lambda: next(draws))
    assert verified['status'] == 'EXACT_VERIFIED_FAMILY_WORD' and verified['trials'] == 3
    assert verified['word'] == (3,2,1)
    assert [row['total'] for row in verified['report']['rows']] == [50,51,50]
    assert verified['actual_validation_fee'] == 437
    audit['forcedRealSortingFamilySearch'] = dict(trials=3, word=(3,2,1), totals=(50,51,50), actualValidationFee=437)

    # The production wrapper returns an exact family certificate, without
    # pretending that the small observed costs prove the asymptotic risk lemma.
    n = 98305
    Factual = [tuple(range(n))]
    x = list(range(n));x[0],x[1]=x[1],x[0];Factual.append(tuple(x))
    x = list(range(n));x[-1],x[-2]=x[-2],x[-1];Factual.append(tuple(x))
    production = construct_family_word(Factual, source=lambda width: 0, max_passes=100)
    assert production['status'] == 'EXACT_VERIFIED_FAMILY_WORD'
    assert production['parameters']['q'] == 3 and len(production['word']) == 2
    assert production['report']['passed']
    audit['literalProductionFiniteFamilyInputs'] = len(Factual)

    # Genuine full S8 cover, exact radius and independent actual worst cost.
    universe = tuple(permutations(range(8)))
    cover = cover_certificate((3,2,1), family, universe, state_limit=200000)
    assert cover['status'] == 'EXACT_STATED_UNIVERSE_COVER'
    assert cover['inputs'] == 40320 and cover['actual_worst'] <= cover['worst_upper']
    checks = 0
    for x in universe:
        fee = sum(ordinary_word(x, (3,2,1))[1:])
        local = min(sum(ordinary_word(y, (3,2,1))[1:])+2*distance(x,y) for y in family)
        assert fee <= local
        checks += 1
    audit['exactFullS8Cover'] = cover
    audit['independentInputwiseCoverTransfers'] = checks

    confidence = 0
    for M in list(range(1, 1001))+[1 << 20, 1 << 100, 1 << 1000]:
        p = family_parameters(100, M)
        assert p['one_word_failure_upper'] <= F(1,4)
        assert p['expected_trials_upper'] <= F(4,3)
        assert p['expected_validation_fee_upper'] <= F(4,3)*M*p['word_parameters']['total_Lp_upper']
        confidence += 1
    audit['exactFiniteFamilyProbabilityParameters'] = confidence

    unknown = 0
    result = sample_risk_word((1 << 32)+1, 4, max_passes=0)
    assert result['status'] == 'UNKNOWN' and result['word'] is None;unknown += 1
    result = sample_risk_word(32771, 1, lambda width: (1 << width)-1, draw_limit=1)
    assert result['status'] == 'UNKNOWN' and result['word'] is None;unknown += 1
    result = search_family(family, 55, lambda: (1,), max_trials=2)
    assert result['status'] == 'UNKNOWN' and result['word'] is None;unknown += 1
    result = search_family(family, 55, lambda: (_ for _ in ()).throw(AssertionError()), max_evaluations=0)
    assert result['status'] == 'UNKNOWN' and result['word'] is None;unknown += 1
    result = cover_certificate((3,2,1), family, universe, state_limit=1)
    assert result['status'] == 'UNKNOWN' and result['radius'] is None;unknown += 1
    audit['actualUnknownBudgetBranches'] = unknown

    Path('scratch-root-whole-word-moment-risk-audit.json').write_text(
        json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == '__main__':
    main()
