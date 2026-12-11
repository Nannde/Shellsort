"""All-N pre-INPUT random Shellsort and canonical mean-optimal finite selection.

The deterministic theorem is for the original uniform INPUT mean, NOT the
worst INPUT of a selected fixed word. Actual gap order is retained. Bounded
enumeration helpers use supplied finite supports and report that scope.
"""
from fractions import Fraction as F
from itertools import permutations, product
from scratch_root_uniform_annealed_word_constructor import Bits, WorkLimit, ordinary_word
from scratch_root_periodic_odd_gap_annealing import pratt_below
from scratch_root_binary_large_sieve_drift import BINARY_DELTA, NUMERIC_NOISE

STOP = 1 << 14
ENERGY_MULTIPLIER = 1 << 64
FEE_MULTIPLIER = 1 << 51


def temperature_plan(n, max_passes=1000000):
    if not isinstance(n, int) or n < 1:
        raise ValueError('positive integer length required')
    h = (n-1)//2
    if h < STOP:
        word = pratt_below(n)
        if max_passes is not None and len(word) > max_passes:
            return dict(status='UNKNOWN', temperatures=None, base=None, reason='base pass budget')
        return dict(status='BASE', temperatures=(), base=word)
    temps = []
    while h >= STOP:
        if max_passes is not None and len(temps)+1 >= max_passes:
            return dict(status='UNKNOWN', temperatures=None, base=None, reason='annealing pass budget')
        temps.append(h)
        next_h = (8191*h+8191)//8192
        assert next_h < h and 8192*next_h >= 8191*h
        assert (1 << 14)*next_h <= ((1 << 14)-1)*h
        h = next_h
    return dict(status='ANNEAL', temperatures=tuple(temps), base=None)


def sample_word(n, source=None, max_passes=1000000, draw_limit=None):
    plan = temperature_plan(n, max_passes)
    if plan['status'] == 'UNKNOWN':
        return dict(status='UNKNOWN', word=None, reason=plan['reason'])
    bits = source if isinstance(source, Bits) else Bits(source, draw_limit)
    start_calls, start_bits = bits.draws, bits.bits
    try:
        if plan['status'] == 'BASE':
            word = plan['base']
        else:
            gaps = []
            for h in plan['temperatures']:
                first = h | 1; count = (h+1)//2
                gaps.append(first+2*bits.below(count))
            word = tuple(gaps)+(1,)
    except WorkLimit as exc:
        return dict(status='UNKNOWN', word=None, reason=str(exc))
    assert all(1 <= g < n for g in word)
    assert n == 1 or word[-1] == 1
    b = n.bit_length()
    return dict(status='PRE_INPUT_RANDOM_WORD_LAW', word=word, n=n,
                passes=len(word), temperatures=plan['temperatures'], mode=plan['status'],
                random_draws=bits.draws-start_calls, random_bits=bits.bits-start_bits,
                expected_random_bits_upper=2*b*len(plan['temperatures']),
                per_fixed_input_word_mean_total_upper=FEE_MULTIPLIER*n*b if n > 1 else 0,
                deterministic_total_upper=n*(n-1)+2*n*len(word),
                scope='expectation is over WORD for EACH fixed INPUT; not the maximum '
                      'INPUT cost of a particular sampled or mean-selected fixed word')


def parameter_certificate(n):
    if not isinstance(n, int) or n < 1:
        raise ValueError('positive integer length required')
    ratio = F(8191, 8192)
    assert ENERGY_MULTIPLIER*(ratio*ratio-(1-BINARY_DELTA)) >= NUMERIC_NOISE
    b = n.bit_length()
    high_coefficient = (1 << 34)+2
    last_coefficient = (1 << 49)+2
    assert high_coefficient*(1 << 14)*b+last_coefficient <= FEE_MULTIPLIER*b
    return dict(status='PROVED_ALL_N_PARAMETER_CERTIFICATE', n=n,
                max_passes=(1 << 14)*b+1, energy_multiplier=ENERGY_MULTIPLIER,
                high_total_per_size=high_coefficient, final_total_per_size=last_coefficient,
                total_word_mean_upper=FEE_MULTIPLIER*n*b if n > 1 else 0,
                scope='all ordinary inputs; actual comparisons and scans included')


def exact_mean(word, n, max_inputs=100000):
    from math import factorial
    if n < 1 or n > 10 or factorial(n) > max_inputs:
        return dict(status='UNKNOWN', mean=None, reason='original INPUT enumeration budget')
    total = 0; count = 0
    for x in permutations(range(n)):
        out, W, C, B = ordinary_word(x, word)
        if out != tuple(range(n)):
            raise ValueError('candidate word does not sort ALL supplied inputs')
        total += W+C+B; count += 1
    return dict(status='EXACT_ORIGINAL_INPUT_MEAN', mean=F(total, count), inputs=count)


def finite_selector(n, candidates, max_inputs=100000, max_words=100000):
    """Exact PROVIDED-support calibration; the theorem uses the full support."""
    best = None; means = []; checked = 0
    for w in candidates:
        if checked >= max_words:
            return dict(status='UNKNOWN', word=None, reason='candidate budget')
        w = tuple(w)
        if any(not isinstance(g, int) or not 1 <= g < n for g in w):
            raise ValueError('legal fixed gaps required')
        value = exact_mean(w, n, max_inputs)
        if value['mean'] is None:
            return dict(status='UNKNOWN', word=None, reason=value['reason'])
        item = (value['mean'], w)
        if best is None or item < best:
            best = item
        means.append(value['mean']); checked += 1
    if best is None:
        raise ValueError('nonempty finite support required')
    return dict(status='EXACT_PROVIDED_SUPPORT_SELECTOR', word=best[1], mean=best[0],
                word_average=sum(means, F(0))/checked, candidates=checked,
                scope='provided finite set only; not the enormous canonical full-support minimizer')


def small_support(n, temperatures, word_limit=100000):
    """Finite calibration product law; arbitrary temperatures are labelled."""
    sets = []
    count = 1
    for h in temperatures:
        if not isinstance(h, int) or h < 3 or 2*h > n:
            raise ValueError('calibration temperatures must give legal full odd bands')
        choices = tuple(range(h | 1, 2*h, 2)); count *= len(choices)
        if count > word_limit:
            return dict(status='UNKNOWN', words=None, reason='provided product support budget')
        sets.append(choices)
    words = tuple(tuple(w)+((1,) if n > 1 else ()) for w in product(*sets))
    return dict(status='CALIBRATION_SUPPORT', words=words,
                scope='not the production temperature plan, no separate asymptotic claim')
