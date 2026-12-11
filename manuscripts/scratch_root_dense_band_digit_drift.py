"""Period-independent positive energy drift from paid sparse additive bases.

All passes are ordinary complete insertion sorts.  The random law is the
FULL set of odd gaps in [h,2h), independent of INPUT.  Sparse words are
proof certificates and include their anchor acquisition pass.  The drift
has explicit losses; it is not a constant contraction theorem.
"""
from fractions import Fraction
from heapq import heappop, heappush
from math import isqrt
from scratch_root_uniform_annealed_word_constructor import ordinary_word


def _check_temperature(h):
    if not isinstance(h, int) or h < 3:
        raise ValueError('integer temperature h>=3 required')


def odd_band(h):
    _check_temperature(h)
    return tuple(range(h | 1, 2 * h, 2))


def ceil_root(value, degree):
    if not isinstance(value, int) or value < 1 or not isinstance(degree, int) or degree < 1:
        raise ValueError('positive integer value and degree required')
    if degree == 1:
        return value
    if value == 1:
        return 1
    if degree >= (value - 1).bit_length():
        return 2
    lo, hi = 1, 1 << ((value.bit_length() + degree - 1) // degree)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** degree >= value:
            hi = mid
        else:
            lo = mid + 1
    return lo


def drift_parameters(h, degree):
    _check_temperature(h)
    if not isinstance(degree, int) or degree < 1:
        raise ValueError('positive integer digit degree required')
    radix = max(2, ceil_root(2 * h, degree))
    size_upper = degree * (radix - 1) + 2
    conductor_upper = 2 * (degree + 25) * h
    return dict(h=h, degree=degree, radix=radix, basis_size_upper=size_upper,
                conductor_upper=conductor_upper,
                delta=Fraction(1, 3 * size_upper),
                scope='all actual integer zero-charge periods; no small-tail assumption')


def offset_basis(h, degree, max_basis=100000):
    p = drift_parameters(h, degree)
    if h < 16:
        return dict(status='SMALL_BAND', offsets=None, parameters=p)
    m = p['radix']
    if max_basis is not None and p['basis_size_upper'] > max_basis:
        return dict(status='UNKNOWN', offsets=None, parameters=p, reason='digit construction budget')
    L = h // 8
    offsets = {0, L}
    power = 1
    for _ in range(degree):
        if power >= 2 * h:
            break
        for digit in range(1, min(m, (2 * h - 1) // power + 1)):
            offsets.add((digit * power) % L)
        power *= m
    offsets = tuple(sorted(offsets))
    assert len(offsets) <= p['basis_size_upper']
    assert offsets[0] == 0 and offsets[-1] == L
    return dict(status='EXACT_DIGIT_BASIS', offsets=offsets, L=L, parameters=p)


def digit_representation(value, basis):
    """Represent 0<=value<2h by <=degree+31 nonnegative offsets."""
    if basis['status'] != 'EXACT_DIGIT_BASIS':
        raise ValueError('constructed digit basis required')
    h = basis['parameters']['h']; degree = basis['parameters']['degree']
    m = basis['parameters']['radix']; L = basis['L']
    if not isinstance(value, int) or not 0 <= value < 2 * h:
        raise ValueError('integer 0<=value<2h required')
    terms = []
    rest = value; power = 1
    for _ in range(degree):
        rest, digit = divmod(rest, m)
        v = digit * power
        quotient, remainder = divmod(v, L)
        terms.extend([L] * quotient)
        if remainder:
            terms.append(remainder)
        power *= m
    assert rest == 0 and sum(terms) == value
    assert len(terms) <= degree + 31
    assert all(b in basis['offsets'] for b in terms)
    return tuple(terms)


def anchors(h):
    _check_temperature(h)
    if h < 16:
        return ()
    return range(h | 1, (3 * h + 1) // 2, 2)


def connector(h, degree, anchor=None, max_basis=100000):
    basis = offset_basis(h, degree, max_basis)
    p = basis['parameters']
    if basis['status'] == 'UNKNOWN':
        return dict(status='UNKNOWN', word=None, parameters=p, reason=basis['reason'])
    if basis['status'] == 'SMALL_BAND':
        return dict(status='PROVED_CONNECTOR', word=odd_band(h), parameters=p,
                    offsets=None, anchor=None,
                    scope='finite small-band coprime first pair; all acquisition passes paid')
    J = anchors(h)
    anchor = J[0] if anchor is None else anchor
    if anchor not in J:
        raise ValueError('anchor must be odd and lie in [h,3h/2)')
    word = tuple(anchor + 2 * b for b in basis['offsets'])
    assert all(h <= g < 2*h and g % 2 == 1 for g in word)
    return dict(status='PROVED_CONNECTOR', word=word, parameters=p,
                offsets=basis['offsets'], anchor=anchor, basis=basis,
                scope='literal same-band complete passes; anchor order is acquired here')


def residue_witness(residue, certificate):
    if certificate['status'] != 'PROVED_CONNECTOR' or certificate['anchor'] is None:
        raise ValueError('large-band anchored connector required')
    q = certificate['anchor']; basis = certificate['basis']
    if not isinstance(residue, int) or not 0 <= residue < q:
        raise ValueError('canonical residue required')
    a = (residue * ((q + 1) // 2)) % q
    terms = digit_representation(a, basis)
    gaps = tuple(q + 2 * b for b in terms)
    value = sum(gaps)
    assert value % q == residue
    assert value < certificate['parameters']['conductor_upper']
    return dict(value=value, gaps=gaps, offset=a)


def exact_apery(word, state_limit=100000):
    word = tuple(sorted(set(word)))
    if not word or any(not isinstance(g, int) or g < 1 for g in word):
        raise ValueError('nonempty positive integer support required')
    q = word[0]
    if state_limit is not None and q > state_limit:
        return dict(status='UNKNOWN', values=None, reason='Apéry residue budget')
    distances = [None] * q; distances[0] = 0; heap = [(0, 0)]
    while heap:
        value, r = heappop(heap)
        if distances[r] != value:
            continue
        for g in word:
            j = (r + g) % q; next_value = value + g
            if distances[j] is None or next_value < distances[j]:
                distances[j] = next_value; heappush(heap, (next_value, j))
    if any(v is None for v in distances):
        return dict(status='NONCOFINITE', values=tuple(distances), conductor=None)
    return dict(status='EXACT_APERY', values=tuple(distances), conductor=max(distances)-q+1)


def binary_inventory(values, g):
    """Independent finite binary inventory and moment, using exact counts."""
    x = tuple(values)
    if any(v not in (0, 1) for v in x) or not isinstance(g, int) or g < 1:
        raise ValueError('binary input and positive integer gap required')
    zeros = tuple(i for i, v in enumerate(x) if v == 0)
    tau = len(zeros); counts = [0] * g
    for i in zeros:
        counts[i % g] += 1
    moment = sum(zeros) - tau * (tau - 1) // 2
    inversions = sum(i // g for i in zeros) - sum(a * (a - 1) // 2 for a in counts)
    post_moment = moment - g * inversions
    return dict(moment=moment, inversions=inversions, post_moment=post_moment,
                counts=tuple(counts))


def energy_lower_bound(Q, size, h, degree):
    if not isinstance(Q, int) or Q < 0 or not isinstance(size, int) or size < 1:
        raise ValueError('nonnegative integer energy and positive size required')
    p = drift_parameters(h, degree)
    noise = size * (p['conductor_upper'] - 1) ** 2
    gain = p['delta'] * max(0, Q - noise)
    return dict(status='PROVED_BAND_MEAN_GAIN_LOWER', gain_lower=gain,
                next_energy_upper=Q-gain, noise_energy=noise, parameters=p,
                scope='conditional on any actual prefix; random FULL odd band, not INPUT reset')


def binary_lower_bound(moment, h, degree):
    p = drift_parameters(h, degree)
    noise = p['conductor_upper'] ** 2 // 4
    return p['delta'] * max(0, moment - noise)


def connector_move_upper(Q, size, certificate):
    if certificate['word'] is None:
        return dict(status='UNKNOWN', moves_upper=None)
    h = certificate['parameters']['h']; r = len(certificate['word'])
    if not isinstance(Q, int) or Q < 0 or not isinstance(size, int) or size < 2*h:
        raise ValueError('nonnegative integer Q and ordinary size>=2h required')
    root = isqrt(size * Q)
    if root * root < size * Q:
        root += 1
    bound = (2 * r * root + h - 1) // h
    return dict(status='PROVED_PAID_CONNECTOR_UPPER', moves_upper=bound,
                total_upper=2 * bound + 2 * size * r,
                scope='ordinary size>=2h; actual initial Q, all connector scans included')
