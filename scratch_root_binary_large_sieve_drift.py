"""Finite binary modulation identity and explicit constant-drift certificate.

All primitive Fourier energies below are evaluated EXACTLY by divisor
inversion of Parseval, not by floating point trigonometric sampling.
The analytic proof uses an elementary Fejer large-sieve bound plus 517.
"""
from fractions import Fraction as F
from math import isqrt
from scratch_root_dense_band_digit_drift import binary_inventory

BINARY_DELTA = F(1, 1024)
BINARY_NOISE = 1 << 50
NUMERIC_NOISE = 1 << 51


def band_count(h):
    if not isinstance(h, int) or h < 3:
        raise ValueError('integer temperature h>=3 required')
    return (h+1)//2


def primitive_weight(h, d):
    count = band_count(h)
    if not isinstance(d, int) or d < 1:
        raise ValueError('positive integer denominator required')
    if d % 2 == 0:
        return F(0)
    low = (h+d-1)//d
    high = (2*h-1)//d
    multiples = max(0, (high+1)//2-low//2)
    return F(multiples, count)


def deviations(binary):
    x = tuple(binary)
    if any(a not in (0, 1) for a in x):
        raise ValueError('finite binary input required')
    tau = x.count(0)
    f = {}
    for i, a in enumerate(x):
        value = int(a == 0)-int(i < tau)
        if value:
            f[i-tau] = value
    assert sum(f.values()) == 0
    assert all((i >= 0 and a == 1) or (i < 0 and a == -1) for i, a in f.items())
    m = sum(a == 1 for a in f.values())
    M = sum(abs(i)*abs(a) for i, a in f.items())
    assert M >= m*m and len(f) == 2*m
    assert M == binary_inventory(x, 1)['moment']
    return dict(values=f, particles=m, moment=M, threshold=tau)


def parseval_energy(f, d):
    counts = {}
    for i, a in f.items():
        r = i % d
        counts[r] = counts.get(r, 0)+a
    return d*sum(a*a for a in counts.values())


def primitive_energies(f, maximum, work_limit=1000000):
    if not isinstance(maximum, int) or maximum < 1:
        raise ValueError('positive integer denominator cap required')
    if maximum*(len(f)+maximum) > work_limit:
        return dict(status='UNKNOWN', values=None, reason='exact primitive-energy budget')
    values = [0]*(maximum+1)
    for d in range(1, maximum+1):
        values[d] = parseval_energy(f, d)-sum(values[e] for e in range(1, d) if d % e == 0)
        assert values[d] >= 0
    assert values[1] == sum(f.values())**2
    return dict(status='EXACT_PRIMITIVE_ENERGIES', values=tuple(values))


def modulation_identity(binary, g):
    x = tuple(binary); n = len(x); tau = x.count(0)
    data = deviations(x)
    residues = [0]*g
    for i, a in enumerate(x):
        residues[i % g] += int(a == 0)-int(i < tau)
    quadratic = F(g*sum(a*a for a in residues), 2)
    linear = F(0)
    for r, a in enumerate(residues):
        base = max(0, (tau-1-r)//g+1)
        linear += (r+g*(F(base)-F(1, 2))-tau)*a
    post = binary_inventory(x, g)['post_moment']
    assert quadratic+linear == post
    assert abs(linear) <= g*data['particles']
    assert 2*quadratic == parseval_energy(data['values'], g)
    return dict(moment=data['moment'], particles=data['particles'],
                quadratic=quadratic, linear=linear, post_moment=post)


def restricted_sieve_upper(moment, particles, L):
    if any(not isinstance(a, int) for a in (moment, particles, L)) or moment < particles**2 or particles < 0 or L < 2:
        raise ValueError('integer binary moment>=particles^2 and L>=2 required')
    # bit_length(2L-1) >= log2(2L), exact at powers of two.
    log_upper = (2*L-1).bit_length()
    return 16384*(log_upper*moment+L*particles)


def high_frequency_bound(moment, particles, h, b):
    if h < 3 or b < 1:
        raise ValueError('positive cutoff exponent and h>=3 required')
    D = 1 << b
    coefficient = F(40960*(4*b+10), D)
    return dict(moment_coefficient=coefficient, particle_coefficient=655360,
                upper=coefficient*moment+655360*h*particles)


def constant_certificate():
    b = 64; D = 1 << b; T = D*D
    t = (2*T-1).bit_length(); delta = F(1, 3*(t+2))
    low_error = F(10, D)
    high_error = F(40960*(4*b+10), D)
    assert t == 129 and delta == F(1, 393)
    assert low_error+high_error <= delta/4
    assert delta/2 >= BINARY_DELTA
    large_noise = 128+(1 << 40)/delta
    assert large_noise <= BINARY_NOISE
    # h<T: 517 with t_h<=129, delta_h>=1/393. Coarse noise suffices.
    assert F((t+25)**2, 15) <= 2048 <= BINARY_NOISE
    return dict(status='PROVED_CONSTANT_CERTIFICATE', cutoff_exponent=b, D=D, T=T,
                low_degree=t, low_delta=delta, coefficient_error=low_error+high_error,
                large_noise_upper=large_noise, binary_delta=BINARY_DELTA,
                binary_noise=BINARY_NOISE, numeric_noise=NUMERIC_NOISE,
                scope='finite ordinary arrays; conditional on arbitrary actual prefix')


def binary_drift_upper(moment, h):
    band_count(h)
    return (1-BINARY_DELTA)*moment+BINARY_NOISE*h*h


def numeric_drift_upper(energy, size, h):
    band_count(h)
    if not isinstance(size, int) or size < 2*h:
        raise ValueError('ordinary size>=2h required for all sampled gaps to be legal')
    return (1-BINARY_DELTA)*energy+NUMERIC_NOISE*size*h*h


def reverse_binary_moment_after(size, g):
    """Exact descriptor: floor(size/2) HIGH then the remaining LOWs."""
    half = size//2; tau = size-half
    positions = (half+size-1)*tau//2
    M = positions-tau*(tau-1)//2
    after = 0
    for r in range(g):
        first = half+(r-half) % g
        length = 0 if first >= size else (size-1-first)//g+1
        after += r*length+g*length*(length-1)//2
    after -= tau*(tau-1)//2
    assert 0 <= after <= M
    return M, after
