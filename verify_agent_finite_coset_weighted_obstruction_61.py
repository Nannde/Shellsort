"""Exact finite-coset weighted obstruction audit; registered sources read-only.

No permutations or large regular lists are constructed. All inequalities used
for rejection certificates are exact integer or Fraction comparisons.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import hashlib
import json
import math

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'scratch-agent-finite-coset-weighted-obstruction-audit-61.json'
DEPENDENCY = ROOT / 'scratch-agent-full-prefix-g-grid-certificate-audit-61.md'


def ceildiv(a, b):
    return (a + b - 1) // b


def integer_root(value, degree):
    """The exact floor of value**(1/degree), including value=0."""
    assert value >= 0 and degree >= 1
    low = 0
    high = 1 << ceildiv(max(1, value.bit_length()), degree)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle ** degree <= value:
            low = middle
        else:
            high = middle
    assert low ** degree <= value < (low + 1) ** degree
    return low


def simultaneous_witness(g, residues, Q):
    """Construct the actual finite pigeonhole collision, not a search claim."""
    L = len(residues)
    assert L >= 1 and Q >= 1 and Q ** L < g
    buckets = {}
    for h in range(Q ** L + 1):
        bucket = tuple(((h * r) % g) * Q // g for r in residues)
        if bucket in buckets:
            earlier = buckets[bucket]
            z = h - earlier
            assert 1 <= z <= Q ** L
            assert all(Q * min((z*r) % g, (-z*r) % g) < g
                       for r in residues)
            return z
        buckets[bucket] = h
    raise AssertionError('Pigeonhole collision missing')


def centered_numerator(value, modulus):
    remainder = value % modulus
    return remainder if 2*remainder <= modulus else remainder-modulus


def check_window(g, residues, Q, b):
    """Check exact character, phase and squared-sine bounds at real gaps."""
    z = simultaneous_witness(g, residues, Q)
    S = 1 << g.bit_length()
    A, a = divmod(S, g)
    assert 0 < a < g and S > g
    u = z*A
    assert 1 <= u < S
    Z = sum(Fraction(1, 2**k*(k+1)**2) for k in range(b+1))
    assert Z >= 1
    weighted_proxy = Fraction(0)
    checks = 0
    for k in range(b+1):
        low, high = S << k, (S << (k+1))-1
        proxies = []
        for r in (0,)+tuple(residues):
            first = low+(r-low) % g
            last = high-(high-r) % g
            assert low <= first <= last <= high
            middle = first+((last-first)//(2*g))*g
            for v in set((first, middle, last)):
                assert low <= v <= high and v % g == r % g
                centered = centered_numerator(z*r, g)
                error = Fraction(centered, g)-Fraction(z*a*v, g*S)
                phase = Fraction(u*v, S)
                assert (phase-error).denominator == 1
                # sin^2(pi*phase) <= 10*error^2. This proxy is exact.
                proxy = 10*error*error
                band_bound = Fraction(20, Q*Q)+Fraction(80*a*a*z*z*4**k, g*g)
                assert proxy <= band_bound
                proxies.append(proxy)
                checks += 1
        weighted_proxy += Fraction(1, 2**k*(k+1)**2)/Z * max(proxies)
    weighted_bound = Fraction(20, Q*Q)+Fraction(160*a*a*Q**(2*len(residues))*2**b, g*g)
    assert weighted_proxy <= weighted_bound
    return checks


def optimizer_check(g, a, b, L):
    x = Fraction(a*a*2**b, g*g)
    Q = max(1, integer_root((g*g)//(a*a*2**b), 2*L+2))
    assert Q**L < g
    raw = Fraction(20, Q*Q)+160*x*Q**(2*L)
    energy_upper = min(Fraction(1), raw)
    # Removes the fractional power from the claimed 240*x**(1/(L+1)).
    assert energy_upper**(L+1) <= 240**(L+1)*x
    if Q >= 2:
        assert Q**(2*L+2)*x <= 1
        assert 4**(L+1)*Q**(2*L+2)*x >= 1
    return Q


def threshold_row(m, L):
    g = (1 << m)-5
    k = math.isqrt(4*(m+1))
    k += int(k*k < 4*(m+1))
    lhs = 240**(L+1)*25*m**3*3**(k*(L+1))
    rhs = g*g
    return dict(m=m, nonzero_coset_limit=L, required_energy_lower=f'1/3^{k}',
                integer_threshold_exponent=k,
                exact_integer_rejection=lhs < rhs,
                lhs_bit_length=lhs.bit_length(), rhs_bit_length=rhs.bit_length(),
                condition='240^(L+1)*25*m^3*3^(k*(L+1)) < (2^m-5)^2',
                spectral_cutoff_and_window_fitting_required=True)


def main():
    before_hash = hashlib.sha256(DEPENDENCY.read_bytes()).hexdigest().upper()
    witnesses = phase_checks = 0
    # Exhaust all nonzero coset sets in these finite odd moduli; no randomness.
    for g in range(3, 20, 2):
        for L in range(1, 4):
            for residues in combinations(range(1, g), L):
                for Q in range(1, 4):
                    if Q**L >= g:
                        continue
                    simultaneous_witness(g, residues, Q)
                    witnesses += 1
                    # Endpoint phase checks on a deterministic subcollection;
                    # witness checks themselves cover every combination above.
                    if residues[0] == 1 and (L == 1 or residues[-1] == g-1):
                        phase_checks += check_window(g, residues, Q, 3)
    # More dimensions, repeated residues and zero-padded support vectors.
    additional = [
        (101, (1,17,39,86), 2),
        (257, (1,3,7,15,31), 3),
        (101, (0,0,1,1), 2),
        (1009, (2,23,71,144,389,900), 3),
    ]
    for g, residues, Q in additional:
        phase_checks += check_window(g, residues, Q, 4)
        witnesses += 1

    optimizer_checks = 0
    rounded_scale_histogram = {}
    for g in range(3, 64, 2):
        for a in (1, g//2, g-1):
            for b in range(6):
                for L in range(1, 9):
                    Q = optimizer_check(g, a, b, L)
                    rounded_scale_histogram[str(Q)] = rounded_scale_histogram.get(str(Q), 0)+1
                    optimizer_checks += 1

    rejection_rows = []
    # Find useful modest first dyadic m certificates, then independently check
    # a conservative quadratic scale. Both are exact analytic certificates.
    for L in (1,2,3,4,8,16,32,64):
        m = 16
        while not threshold_row(m, L)['exact_integer_rejection']:
            m *= 2
        rejection_rows.append(threshold_row(m, L))
        conservative_m = 64*(L+1)**2
        conservative = threshold_row(conservative_m, L)
        assert conservative['exact_integer_rejection']
        rejection_rows.append(conservative)

    scale_checks = 0
    for m in range(16, 1025):
        g = (1 << m)-5
        jbar = (m-1).bit_length()
        assert m*m+g+jbar < (1 << (m+1))
        for j in range(jbar+1):
            for b in range(jbar+1):
                if 1 << (b+j+1) >= m:
                    continue
                a = 5*(1 << j)
                assert a < g and a <= 5*m and 1 << b <= m
                assert a*a*(1 << b) <= 25*m**3
                # pow(2,n,g)=5 is a hypothesis; multiplying it by 2^j
                # gives a literally, since a<g. No huge n is constructed.
                scale_checks += 1

    # A concrete fully specified dyadic certificate with genuine old-window
    # fitting, using the frozen row m=24,n=15124 only for its scale arithmetic.
    m, n, j, L = 24, 15124, 0, 1
    g = (1 << m)-5
    assert pow(2, n, g) == 5 and m*m <= n < m*m+g
    S = 1 << n
    lnS = n*math.log(2)
    t = 2*math.sqrt(math.log(lnS))
    b = math.floor(t/(4*math.log(2)))
    r = math.ceil(max(128,16*lnS/math.log(lnS)))
    grid_t = ceildiv(S-28*r,32*r*g)
    K = (S-5)//g-8*grid_t
    q = K*g-2
    N = q*m
    P = 1 << (N.bit_length()-1)
    assert (S << (b+1)) <= P
    a = S % g
    Q = optimizer_check(g, a, b, L)
    z = simultaneous_witness(g, (1,), Q)
    u = z*(S//g)
    assert 1 <= u < S
    energy_bound = Fraction(20,Q*Q)+Fraction(160*a*a*Q**(2*L)*(1 << b),g*g)
    # Exact b=2 certification: 2/3<ln2<7/10, e<3.
    # n*ln2>10000>3^8>e^8 gives t>2sqrt8>8ln2.
    # n<2^14 gives t<2sqrt14<8<12ln2.
    assert Fraction(2,3)*n > 10000 > 3**8
    assert n < 1 << 14 and 32 > (8*Fraction(7,10))**2
    assert b == 2
    k = 8
    lower = Fraction(1,3**k)
    assert energy_bound < lower
    concrete = dict(m=m,n=n,j=j,b=b,nonzero_coset_residues=[1],zero_coset_also_allowed=True,
                    Q=Q,z=z,character='z*floor(S/g)',character_is_tested_nonzero=True,
                    weighted_energy_upper=str(energy_bound),required_energy_lower=str(lower),
                    exact_rejection=True,full_old_window_fits=True,
                    above_registered_fixed_spectral_cutoff_not_asserted=True)

    assert hashlib.sha256(DEPENDENCY.read_bytes()).hexdigest().upper() == before_hash
    audit = dict(all_checks_passed=True,
        dependency=dict(path=DEPENDENCY.name,sha256=before_hash),
        pigeonhole_witness_checks=witnesses,exact_endpoint_phase_and_energy_checks=phase_checks,
        rounded_optimizer_checks=optimizer_checks,rounded_scale_histogram=rounded_scale_histogram,
        fitting_scale_arithmetic_checks=scale_checks,
        large_scale_exact_rejection_certificates=rejection_rows,
        concrete_fitting_window_certificate=concrete,
        conclusion='Any fixed finite number of extra nonzero cosets, together with the zero coset, fails every actually tested fitting older-prefix weighted window for sufficiently large m.',
        necessary_coset_count='L+1 >= (2 ln g-ln25-3 ln m)/(ln240+2 sqrt(m+1)); hence L=Omega(sqrt(m)).',
        scope=['Common coset union across the entire window.',
               'Only windows that both fit and exceed the registered cutoff are rejected.',
               'No AL3 argument, no temporal packing lemma, no all-input sorting cost theorem.',
               'No astronomical permutation or regular list is materialized.'])
    OUT.write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(all_checks_passed=True,pigeonhole_witness_checks=witnesses,
        endpoint_phase_and_energy_checks=phase_checks,optimizer_checks=optimizer_checks,
        fitting_scale_checks=scale_checks,
        first_dyadic_rejection_rows=[{'L':row['nonzero_coset_limit'],'m':row['m']}
            for row in rejection_rows[::2]],
        concrete_fitting_certificate=concrete),indent=2))


if __name__ == '__main__':
    main()

