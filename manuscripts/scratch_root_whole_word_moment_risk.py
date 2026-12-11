"""Whole-word moment risk and exact finite-family verification.

Risk is over a pre-INPUT word law. A finite-family certificate is exact for
that stated family, not an ALL-input worst certificate. The family-search
protocol never substitutes independently chosen words for different inputs.
"""
from fractions import Fraction as F
from scratch_root_uniform_annealed_word_constructor import Bits, WorkLimit, ordinary_word
from scratch_root_periodic_odd_gap_annealing import pratt_below
from scratch_root_coherent_word_grammar_potential import distance

DELTA = F(1, 1024)
NOISE = 1 << 51
ENERGY = 1 << 64
COST = 1 << 51


def original_eighth_certificate():
    alpha = F(8191, 8192); energy = 1 << 76
    margins = tuple(alpha**(2*s)-(1-DELTA)-F(NOISE, energy) for s in range(1, 5))
    assert min(margins) >= 0
    high = (1 << 40)+2; final = (1 << 55)+2
    assert high*(1 << 14)+final <= 1 << 57
    return dict(status='PROVED_SAME_519_LAW_EIGHTH_MOMENT', degree=8,
                energy_multiplier=energy, margins=margins,
                total_L8_per_n_bitlength=1 << 57,
                scope='same 519 word law; no slowing and no INPUT distribution assumption')


def risk_parameters(n, q):
    if not isinstance(n, int) or n < 1 or not isinstance(q, int) or q < 1:
        raise ValueError('positive integer size and energy moment degree required')
    denominator = 8192*q; stop = 16384*q
    # Bernoulli: alpha_q^(2s)>=1-2s/denominator>=1-delta/4 for s<=q.
    assert F(2*q, denominator) == DELTA/4
    assert F(NOISE, ENERGY) == DELTA/8
    assert 1-DELTA+F(NOISE, ENERGY) <= 1-DELTA/4
    b = n.bit_length()
    high = (1 << 34)+2; final = (1 << 49)*q+2
    assert high*16384*q*b+final <= COST*q*b
    return dict(status='PROVED_TUNABLE_WHOLE_WORD_MOMENT', size=n, q=q,
                cost_degree=2*q, denominator=denominator, stop=stop,
                total_Lp_upper=COST*q*n*b if n > 1 else 0,
                passes_upper=16384*q*b+1,
                scope='WORD 2q-th moment for each FIXED actual INPUT')


def sample_risk_word(n, q, source=None, max_passes=1000000, draw_limit=None):
    p = risk_parameters(n, q)
    bits = source if isinstance(source, Bits) else Bits(source, draw_limit)
    first_draws, first_bits = bits.draws, bits.bits
    h = (n-1)//2; temps = []
    try:
        if h < p['stop']:
            word = pratt_below(n)
            if max_passes is not None and len(word) > max_passes:
                raise WorkLimit('base pass budget')
        else:
            gaps = []
            while h >= p['stop']:
                if max_passes is not None and len(gaps)+1 >= max_passes:
                    raise WorkLimit('risk pass budget')
                temps.append(h)
                gaps.append((h | 1)+2*bits.below((h+1)//2))
                denominator = p['denominator']
                next_h = ((denominator-1)*h+denominator-1)//denominator
                assert next_h < h
                assert 2*denominator*next_h <= (2*denominator-1)*h
                h = next_h
            word = tuple(gaps)+(1,)
    except WorkLimit as exc:
        return dict(status='UNKNOWN', word=None, reason=str(exc), parameters=p)
    assert all(1 <= g < n for g in word)
    assert n == 1 or word[-1] == 1
    assert len(word) <= p['passes_upper']
    return dict(status='PROVED_RISK_WORD_LAW', word=tuple(word), temperatures=tuple(temps),
                random_draws=bits.draws-first_draws, random_bits=bits.bits-first_bits,
                expected_random_bits_upper=2*n.bit_length()*len(temps), parameters=p,
                scope='all words sort ALL inputs; moment bound concerns randomness of WORD')


def family_parameters(n, family_size):
    if not isinstance(family_size, int) or family_size < 1:
        raise ValueError('nonempty finite family required')
    q = (2*family_size-1).bit_length()
    p = risk_parameters(n, q)
    threshold = 2*p['total_Lp_upper']
    failure = F(family_size, 1 << (2*q))
    assert failure <= F(1, 4)
    return dict(size=n, family_size=family_size, q=q, threshold=threshold,
                one_word_failure_upper=failure,
                expected_trials_upper=1/(1-failure),
                expected_validation_fee_upper=F(family_size*p['total_Lp_upper'], 1)/(1-failure),
                word_parameters=p)


def check_family(word, family, threshold):
    family = tuple(tuple(x) for x in family)
    if not family:
        raise ValueError('nonempty finite family required')
    n = len(family[0])
    if n < 1 or any(len(x) != n or sorted(x) != list(range(n)) for x in family):
        raise ValueError('same-size rank permutations required')
    word = tuple(word)
    if any(not isinstance(g, int) or not 1 <= g < n for g in word):
        raise ValueError('legal fixed gaps required')
    rows = []
    for x in family:
        out, W, C, B = ordinary_word(x, word)
        if out != tuple(range(n)):
            raise ValueError('word failed to sort a stated family input')
        rows.append(dict(W=W, C=C, B=B, total=W+C+B))
    worst = max(row['total'] for row in rows)
    return dict(status='EXACT_FINITE_FAMILY_CHECK', passed=worst <= threshold,
                word=word, family=family, rows=tuple(rows), worst=worst,
                threshold=threshold,
                scope='exactly this SAME fixed word on the explicitly stated finite family')


def search_family(family, threshold, sampler, max_trials=100, max_evaluations=1000000):
    """Exact accept/reject. Termination estimate needs the proved sampler law."""
    family = tuple(tuple(x) for x in family)
    if not family:
        raise ValueError('nonempty finite family required')
    trials = 0; total = 0; evaluations = 0
    while max_trials is None or trials < max_trials:
        if max_evaluations is not None and evaluations+len(family) > max_evaluations:
            return dict(status='UNKNOWN', word=None, trials=trials,
                        reason='finite family evaluation budget')
        word = sampler()
        if isinstance(word, dict):
            if word.get('word') is None:
                return dict(status='UNKNOWN', word=None, trials=trials,
                            reason='word generation budget')
            word = word['word']
        report = check_family(word, family, threshold)
        trials += 1; evaluations += len(family)
        total += sum(row['total'] for row in report['rows'])
        if report['passed']:
            return dict(status='EXACT_VERIFIED_FAMILY_WORD', word=report['word'],
                        report=report, trials=trials, evaluations=evaluations,
                        actual_validation_fee=total,
                        scope='verified only for the stated family, no inferred ALL-input cover')
    return dict(status='UNKNOWN', word=None, trials=trials, reason='trial budget')


def construct_family_word(family, source=None, max_trials=100, max_evaluations=1000000,
                          max_passes=1000000):
    family = tuple(tuple(x) for x in family)
    if not family:
        raise ValueError('nonempty finite family required')
    p = family_parameters(len(family[0]), len(family))
    bits = source if isinstance(source, Bits) else Bits(source)
    result = search_family(family, p['threshold'],
                           lambda: sample_risk_word(p['size'], p['q'], bits, max_passes),
                           max_trials, max_evaluations)
    result['parameters'] = p
    return result


def cover_certificate(word, family, universe, state_limit=100000):
    """Exact stated-universe distance radius, not an automatic all-S_n claim."""
    family = tuple(tuple(x) for x in family)
    universe = tuple(tuple(x) for x in universe)
    if len(universe)*len(family) > state_limit:
        return dict(status='UNKNOWN', radius=None, worst_upper=None)
    if not family:
        raise ValueError('nonempty finite family required')
    n = len(family[0]); word = tuple(word)
    checked = check_family(word, family, n*(n-1)+2*n*len(word))
    if not universe:
        raise ValueError('nonempty explicitly stated universe required')
    if any(len(x) != n or sorted(x) != list(range(n)) for x in universe):
        raise ValueError('universe must contain same-size rank permutations')
    radius = max(min(distance(x, y) for y in family) for x in universe)
    upper = checked['worst']+2*radius
    actual = max(sum(ordinary_word(x, word)[1:]) for x in universe)
    assert actual <= upper
    return dict(status='EXACT_STATED_UNIVERSE_COVER', radius=radius, worst_upper=upper,
                actual_worst=actual, family_worst=checked['worst'], inputs=len(universe),
                scope='only the supplied universe; a full S_n conclusion requires a genuine full cover')
