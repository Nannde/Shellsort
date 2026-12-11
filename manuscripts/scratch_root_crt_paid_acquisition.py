"""Sharp finite acquisition upper and one common CRT radix witness.

All gaps execute standard insertion. Scalar whole-word bounds take O(k)
arithmetic and retain prefix, comparison, and scan fees. Expanded witnesses
need only O(N*k+N log N) work, not q states when q>N. No file writes.
"""
from fractions import Fraction as F
from scratch_root_crt_tensor_rank_budget import tensor_rank_budget


def _choose2(n):
    return n*(n-1)//2


def sorted_chain_inversion_max(length, arity):
    if type(length) is not int or length < 0 or type(arity) is not int or arity < 1:
        raise ValueError('nonnegative length and positive integer arity required')
    rows, tail = divmod(length, arity)
    return _choose2(arity)*_choose2(rows+1)+_choose2(tail)*(rows+1)


def sorted_pass_upper(n, gap, arity):
    if type(n) is not int or n < 1 or type(gap) is not int or gap < 1:
        raise ValueError('positive length and gap required')
    rows, tail = divmod(n, gap)
    return (tail*sorted_chain_inversion_max(rows+1, arity)
            +(gap-tail)*sorted_chain_inversion_max(rows, arity))


def cyclic_block_inversions(arity, phase, length):
    if (type(arity) is not int or arity < 1 or type(phase) is not int
            or not 0 <= phase < arity or type(length) is not int or length < 0):
        raise ValueError('valid cyclic block parameters required')
    rows, tail = divmod(length, arity)
    first = min(tail, arity-phase)
    last = tail-first
    label_sum = first*(2*phase+first-1)//2+_choose2(last)
    return (_choose2(rows)*_choose2(arity)+rows*phase*(arity-phase)
            +rows*(tail*(arity-1)-label_sum)+first*last)


def paid_acquisition_bound(n, radices):
    if type(n) is not int or n < 1:
        raise ValueError('positive ordinary input length required')
    data = tensor_rank_budget(radices)
    ms, q, hs = data['radices'], data['q'], data['generators'][1:]
    rows, tail = divmod(n, q)
    first = tail*_choose2(rows+1)+(q-tail)*_choose2(rows)
    stages = tuple(sorted_pass_upper(n, h, m) for m, h in zip(ms, hs))
    acquisition = first+sum(stages)
    error = F(n*sum(m-1 for m in ms), 2)
    coefficient = F(1, 2*q)+sum((F(m-1, 4*q*(m+1)) for m in ms), F(0))
    expansion_error = n*(1+sum(2*m+1 for m in ms))
    assert abs(acquisition-coefficient*n*n) <= expansion_error
    prefix = tuple(g for g in data['generators'] if g < n)
    word = prefix+((1,) if n > 1 else ())
    scans = sum(n-g for g in word)
    low = max(F(0), acquisition-error)
    tail_upper = min(n*data['move_density_upper'], _choose2(n))
    W = acquisition+tail_upper
    return dict(status='PROVED_PAID_CRT_ACQUISITION_SANDWICH', n=n,
                radices=ms, q=q, generators=data['generators'], prefix=prefix, word=word,
                first_move_upper=first, stage_move_uppers=stages,
                acquisition_move_upper=acquisition,
                common_witness_prefix_lower=low, prefix_joint_loss_upper=error,
                quadratic_move_coefficient=coefficient,
                acquisition_expansion_error=expansion_error,
                tail_move_upper=tail_upper,
                moves_upper=W, moves_lower=low,
                comparisons_upper=W+scans, comparisons_lower=low,
                scans=scans, total_upper=2*W+2*scans,
                total_lower=2*low+scans, tail_scalar=data,
                scope='ALL finite inputs for concrete fixed word; SAME original CRT witness '
                      'nearly attains all acquisition stages; unrestricted optimum remains open')


def crt_acquisition_witness(n, radices, *, max_size=1000000, max_work=3000000):
    bound = paid_acquisition_bound(n, radices)
    ms, q = bound['radices'], bound['q']
    if n > max_size or (max_work is not None and n*(len(ms)+n.bit_length()) > max_work):
        return dict(status='UNKNOWN', input=None, prediction=None,
                    reason='explicit ordinary witness budget')
    us = tuple(q//m for m in ms)
    ivs = tuple(pow(u, -1, m) for u, m in zip(us, ms))
    residues = range(min(n, q))
    digits = {r: tuple((r*iv) % m for m, iv in zip(ms, ivs)) for r in residues}
    # Last acquired coordinate is the highest numeric block priority.
    order = sorted(residues, key=lambda r: digits[r][::-1])
    target = [None]*n
    rank = 0
    for r in order:
        for site in range(r, n, q):
            target[site] = rank
            rank += 1
    assert rank == n
    original = target.copy()
    for r in residues:
        sites = list(range(r, n, q))
        vals = [target[s] for s in sites]
        for site, value in zip(sites, reversed(vals)):
            original[site] = value
    predictions = []
    for m, h, iv in zip(ms, bound['generators'][1:], ivs):
        W = 0
        if h < n:
            for r in range(h):
                length = (n-1-r)//h+1
                W += cyclic_block_inversions(m, (r*iv) % m, length)
        predictions.append(W)
    predicted = bound['first_move_upper']+sum(predictions)
    assert bound['common_witness_prefix_lower'] <= predicted <= bound['acquisition_move_upper']
    return dict(status='EXACT_COMMON_CRT_ACQUISITION_WITNESS', input=tuple(original),
                after_first=tuple(target), first_prediction=bound['first_move_upper'],
                stage_predictions=tuple(predictions), prediction=predicted,
                bound=bound,
                scope='ONE ordinary original input, chronological actual prefix; '
                      'radix order changes this witness, not the leading coefficient')
