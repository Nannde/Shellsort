"""Uniform pre-INPUT word generation and bounded-cost fixed-word learning.

The sorting primitive is ordinary complete insertion Shellsort.  The
distributional theorem assumes independent unbiased bits; seeded PRNGs are
useful for replay only.  A learned word has an ex-ante probability bound,
not an exact per-word mean certificate.  Resource limits return UNKNOWN.
"""
from math import isqrt
from secrets import randbits
from fractions import Fraction
from scratch_root_periodic_odd_gap_annealing import temperatures, pratt_below

BASE_BITS = 256
BASE_CAP = 1 << BASE_BITS


class WorkLimit(Exception):
    pass


class Bits:
    def __init__(self, source=None, draw_limit=None):
        self.source = randbits if source is None else source
        self.draw_limit = draw_limit
        self.draws = self.bits = 0

    def below(self, count):
        if not isinstance(count, int) or count < 1:
            raise ValueError('positive integer range required')
        width = (count - 1).bit_length()
        if not width:
            return 0
        while True:
            if self.draw_limit is not None and self.draws >= self.draw_limit:
                raise WorkLimit('bit draw limit')
            value = self.source(width)
            self.draws += 1
            self.bits += width
            if not isinstance(value, int) or not 0 <= value < (1 << width):
                raise ValueError('bit source returned an invalid bit string')
            if value < count:
                return value


def local_merger(cap, period, bits):
    """Exact product law of 495, without a PRNG-specific seed convention."""
    ts = temperatures(cap, period)
    if not ts:
        cleanup = pratt_below(cap)
        return tuple(cleanup), 0, len(cleanup)
    high = []
    for h in ts:
        first = h | 1
        count = (2 * h - 1 - first) // 2 + 1
        high.append(first + 2 * bits.below(count))
    cleanup = pratt_below(256 * period * period, cap)
    return tuple(high) + cleanup, len(ts), len(cleanup)


def cap_chain(n, base_bits=BASE_BITS):
    if not isinstance(n, int) or n < 1 or not isinstance(base_bits, int) or base_bits < 1:
        raise ValueError('positive size and positive base bit threshold required')
    cap = n
    scale_bits = 0
    chain = []
    while cap > (1 << base_bits):
        b = (cap - 1).bit_length() - 1
        s = isqrt(b)
        period = 1 << s
        child = ((cap - 1) >> s) + 1
        chain.append((cap, b, s, period, child, scale_bits))
        cap = child
        scale_bits += s
    return tuple(chain), cap, scale_bits


def sample_word(n, source=None, max_passes=2000000, draw_limit=None, base_bits=BASE_BITS):
    """Generate before seeing INPUT. Nonstandard base_bits is calibration only."""
    bits = source if isinstance(source, Bits) else Bits(source, draw_limit)
    initial_draws, initial_bits = bits.draws, bits.bits
    chain, leaf, offset = cap_chain(n, base_bits)
    try:
        word = [g << offset for g in pratt_below(leaf)]
        if max_passes is not None and len(word) > max_passes:
            raise WorkLimit('pass limit')
        rows = []
        for cap, b, s, period, child, shift in reversed(chain):
            suffix, L, P = local_merger(cap, period, bits)
            if max_passes is not None and len(word) + len(suffix) > max_passes:
                raise WorkLimit('pass limit')
            word.extend(g << shift for g in suffix)
            rows.append(dict(cap=cap, b=b, period=period, child=child,
                             scale_bits=shift, high=L, cleanup=P))
    except WorkLimit as exc:
        return dict(status='UNKNOWN', word=None, reason=str(exc), draws=bits.draws-initial_draws,
                    random_bits=bits.bits-initial_bits, scope='no partial word or mean certificate returned')
    word = tuple(word)
    assert all(1 <= g < n for g in word)
    assert n == 1 or word[-1] == 1
    p = len(word)
    worst = n * (n - 1) + 2 * n * p
    if not chain:
        analytic = 3 * n * p
    else:
        S = isqrt((n - 1).bit_length() - 1)
        analytic = n * (100000 + 33400 * (S + 2) ** 3)
    certified = base_bits == BASE_BITS
    return dict(status='UNIFORM_WORD_LAW' if certified else 'CALIBRATION_ONLY', word=word,
                n=n, passes=p, rows=tuple(rows), leaf_cap=leaf,
                draws=bits.draws-initial_draws, random_bits=bits.bits-initial_bits,
                expected_random_bits_upper=2 * sum(r['high'] for r in rows) * max(1, n.bit_length()),
                word_input_mean_total_upper=min(worst, analytic) if certified else None,
                deterministic_total_upper=worst,
                scope='mean is over independent pre-INPUT WORD and original uniform INPUT; '
                      'generation cost is separately bounded by polylogarithmic bit work')


def ordinary_word(values, word):
    """Independent literal insertion, including all comparisons and scans."""
    out = list(values)
    n = len(out)
    W = C = B = 0
    for g in word:
        if not isinstance(g, int) or g < 1:
            raise ValueError('positive integer gaps required')
        B += max(0, n - g)
        for i in range(g, n):
            key = out[i]
            j = i
            while j >= g:
                C += 1
                if out[j - g] <= key:
                    break
                out[j] = out[j - g]
                j -= g
                W += 1
            out[j] = key
    assert W <= C <= W + B
    return tuple(out), W, C, B


def uniform_permutation(n, bits):
    x = list(range(n))
    for i in range(n - 1, 0, -1):
        j = bits.below(i + 1)
        x[i], x[j] = x[j], x[i]
    return tuple(x)


def tournament_parameters(H, U, confidence_denominator):
    """The sampler must have a proved E_WORD E_INPUT cost <= U and cost<=H."""
    q = confidence_denominator
    if any(not isinstance(v, int) for v in (H, U, q)) or not 1 <= U <= H or q < 2:
        raise ValueError('integers 1<=U<=H, q>=2 required')
    r = (2 * q - 1).bit_length()
    B = (4 * r * q).bit_length()
    m = (16 * H * B + U - 1) // U
    assert (1 << r) >= 2 * q
    # 2r exp(-mU/(8H)) <= 2r/(4rq)^2 <= 1/(2q).
    assert 4 * r <= (4 * r * q) ** 2 // q
    return dict(candidates=r, samples=m, log_bound=B, H=H, U=U, q=q,
                selected_true_mean_upper=4 * U, failure_probability_upper=Fraction(1, q),
                expected_validation_cost_upper=r * H * (16 * B + 1))


def bounded_tournament(candidate_sampler, input_sampler, evaluator, H, U,
                       confidence_denominator=100, max_evaluations=1000000):
    """Generic conditional PAC theorem. Training inputs must be independent.

    Evaluator returns nonnegative integer cost <=H. The caller supplies a
    mathematical mean certificate for the candidate law; samples cannot
    themselves establish that premise. Shared training inputs are allowed.
    """
    p = tournament_parameters(H, U, confidence_denominator)
    r, m = p['candidates'], p['samples']
    if max_evaluations is not None and r * m > max_evaluations:
        return dict(status='UNKNOWN', selected=None, parameters=p,
                    reason='training work budget; no empirical certificate manufactured')
    candidates = tuple(candidate_sampler() for _ in range(r))
    totals = [0] * r
    for _ in range(m):
        x = input_sampler()
        for j, word in enumerate(candidates):
            fee = evaluator(word, x)
            if not isinstance(fee, int) or not 0 <= fee <= H:
                raise ValueError('cost outside supplied deterministic range')
            totals[j] += fee
    j = min(range(r), key=lambda i: (totals[i], i))
    return dict(status='CONDITIONAL_PAC_SELECTION', selected=candidates[j], index=j,
                sample_totals=tuple(totals), below_threshold=totals[j] <= 3 * m * U,
                parameters=p, evaluations=r * m,
                scope='ex-ante probability guarantee conditional on proved sampler mean; '
                      'not an exact certificate of this particular selected mean')


def learn_fixed_word(n, confidence_denominator=100, source=None,
                     max_evaluations=1000000, max_passes=2000000):
    """Polynomial offline selection; future task INPUT is never inspected."""
    if not isinstance(confidence_denominator, int) or confidence_denominator < 2:
        raise ValueError('integer confidence denominator >=2 required')
    bits = source if isinstance(source, Bits) else Bits(source)
    first = sample_word(n, bits, max_passes=max_passes)
    if first['word'] is None:
        return dict(status='UNKNOWN', word=None, reason=first['reason'])
    if n == 1 or not first['rows'] or 4 * first['word_input_mean_total_upper'] >= first['deterministic_total_upper']:
        return dict(status='DETERMINISTIC_MEAN_UPPER', word=first['word'],
                    mean_upper=min(first['deterministic_total_upper'],
                                   first['word_input_mean_total_upper'] if not first['rows']
                                   else 4 * first['word_input_mean_total_upper']),
                    failure_probability_upper=Fraction(0), training_evaluations=0)
    # The first word has the same independent law as all later candidates.
    pending = [first['word']]

    def candidate():
        if pending:
            return pending.pop()
        result = sample_word(n, bits, max_passes=max_passes)
        if result['word'] is None:
            raise WorkLimit('candidate word work budget')
        assert result['passes'] == first['passes']
        return result['word']

    def evaluate(word, x):
        out, W, C, B = ordinary_word(x, word)
        assert out == tuple(range(n))
        return W + C + B

    try:
        result = bounded_tournament(candidate, lambda: uniform_permutation(n, bits), evaluate,
                                    first['deterministic_total_upper'], first['word_input_mean_total_upper'],
                                    confidence_denominator, max_evaluations)
    except WorkLimit as exc:
        return dict(status='UNKNOWN', word=None, reason=str(exc))
    if result['selected'] is None:
        return dict(status='UNKNOWN', word=None, reason=result['reason'], parameters=result['parameters'])
    return dict(status='PAC_FIXED_WORD', word=result['selected'],
                mean_upper=result['parameters']['selected_true_mean_upper'],
                failure_probability_upper=Fraction(1, confidence_denominator),
                training_evaluations=result['evaluations'],
                scope=result['scope'], parameters=result['parameters'])
