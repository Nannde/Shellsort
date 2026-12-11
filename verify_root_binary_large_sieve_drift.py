"""Exact finite modulation, Farey energies, constant arithmetic and coarea.

No floating Fourier value is used as a certificate. Only NEW518 audit is
written. The Fejer/restricted estimates are proved for all sizes in note518.
"""
from pathlib import Path
from itertools import product, permutations
from fractions import Fraction as F
from random import Random
from math import gcd
import json
from scratch_root_binary_large_sieve_drift import (
    band_count, primitive_weight, deviations, parseval_energy, primitive_energies,
    modulation_identity, restricted_sieve_upper, high_frequency_bound,
    constant_certificate, binary_drift_upper, numeric_drift_upper,
    reverse_binary_moment_after,
)
from scratch_root_dense_band_digit_drift import binary_inventory
from scratch_root_uniform_annealed_word_constructor import ordinary_word


def mobius(n):
    p = 2; parity = 1
    while p*p <= n:
        if n % p == 0:
            n //= p; parity = -parity
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        parity = -parity
    return parity


def ramanujan(d, difference):
    return sum(a*mobius(d//a) for a in range(1, d+1) if d % a == 0 and difference % a == 0)


def direct_primitive(f, d):
    return sum(a*b*ramanujan(d, i-j) for i, a in f.items() for j, b in f.items())


def energy(x):
    return sum((a-i)**2 for i, a in enumerate(x))


def main():
    rng = Random(518)
    audit = dict(status='passed', scope='exact finite checks; all-size proof is note518')
    modulation = moments = binarydrift = 0
    examples = []
    for n in range(1, 11):
        for x in product((0, 1), repeat=n):
            data = deviations(x)
            assert data['moment'] >= data['particles']**2
            moments += 1
            for g in range(1, n+1):
                z = modulation_identity(x, g)
                out, W, C, B = ordinary_word(x, (g,))
                assert z['post_moment'] == binary_inventory(out, 1)['moment']
                assert data['moment']-z['post_moment'] == g*W
                modulation += 1
            for h in range(3, n//2+1):
                mean = F(sum(binary_inventory(x, g)['post_moment'] for g in range(h | 1, 2*h, 2)), band_count(h))
                assert mean <= binary_drift_upper(data['moment'], h)
                binarydrift += 1
    audit.update(exhaustiveBinaryMoments=moments, exactModulationAndLiteralIdentities=modulation,
                 exhaustiveConstantBinaryDriftChecks=binarydrift)

    # Primitive frequencies evaluated by BOTH Parseval divisor inversion and
    # exact Ramanujan pair kernels; these are not numerical roots of unity.
    primitive = sieve = split = 0
    for n in (8, 13, 23, 40, 80, 160):
        for _ in range(12):
            x = tuple(rng.randrange(2) for _ in range(n))
            data = deviations(x); f = data['values']
            phi = primitive_energies(f, 128)['values']
            assert phi is not None
            for d in range(1, 25):
                assert phi[d] == direct_primitive(f, d)
                primitive += 1
            for R in (2, 4, 8, 16, 32, 64):
                total = sum(phi[R:2*R])
                L = 4*R*R
                assert total <= restricted_sieve_upper(data['moment'], data['particles'], L)
                sieve += 1
            for h in (3, 8, 16, 32, 64):
                A = F(sum(parseval_energy(f, g) for g in range(h | 1, 2*h, 2)), 2*band_count(h))
                byprimitive = sum((primitive_weight(h, d)*phi[d]/2 for d in range(2, 2*h)), F(0))
                assert A == byprimitive
                for b in (1, 2, 3, 4):
                    high = sum((primitive_weight(h, d)*phi[d]/2 for d in range((1 << b)+1, 2*h)), F(0))
                    bound = high_frequency_bound(data['moment'], data['particles'], h, b)
                    assert high <= bound['upper']
                    split += 1
    audit.update(independentRamanujanPrimitiveIdentities=primitive,
                 exactRestrictedSieveFareyBlocks=sieve, exactHighFrequencySplitCases=split)

    # Sparse, very distant deviations are the reason 518 needs its restricted
    # estimate rather than a sieve depending on total array span. Each signal
    # still has the required +/-1 sign pattern and a finite binary embedding.
    sparse = 0
    for q in (3, 5, 15, 63, 255, 4095):
        for count in (5, 17, 63):
            f = {q*j+1: 1 for j in range(count)}
            f.update({-q*j-1: -1 for j in range(count)})
            M = sum(abs(i) for i in f)
            assert len(f) == 2*count and sum(f.values()) == 0 and M >= count*count
            phi = primitive_energies(f, 128)['values']
            for R in (2, 4, 8, 16, 32, 64):
                assert sum(phi[R:2*R]) <= restricted_sieve_upper(M, count, 4*R*R)
                sparse += 1
    f = {1 << j: 1 for j in range(1, 201)}
    f.update({-j: -1 for j in range(1, 201)})
    M = sum(abs(i) for i in f)
    phi = primitive_energies(f, 128)['values']
    for R in (2, 4, 8, 16, 32, 64):
        assert sum(phi[R:2*R]) <= restricted_sieve_upper(M, 200, 4*R*R)
        sparse += 1
    audit['exactSparseFarDeviationSieveBlocks'] = sparse

    # Circle separation, multiplicity and low-frequency comparison. The real
    # cutoff is huge; these additionally replay the structural algebra at small
    # cutoffs without claiming their error can already be absorbed.
    separation = weights = lowcomparison = 0
    for R in (2, 4, 8, 16, 32, 64):
        thetas = sorted({F(a, d) for d in range(R, 2*R) for a in range(1, d) if gcd(a, d) == 1})
        if len(thetas) > 1:
            distances = [b-a for a, b in zip(thetas, thetas[1:])]+[1+thetas[0]-thetas[-1]]
            assert min(distances) >= F(1, 4*R*R)
        assert len(thetas) <= 4*R*R
        separation += 1
    for h in range(3, 1003):
        assert band_count(h) == len(range(h | 1, 2*h, 2))
        for d in range(1, 2*h):
            brute = F(sum(g % d == 0 for g in range(h | 1, 2*h, 2)), band_count(h)) if d % 2 else F(0)
            assert primitive_weight(h, d) == brute
            if d > 1:
                assert brute <= F(5, d)
            weights += 1
    for b in range(3, 9):
        D = 1 << b; T = D*D
        for h in (T, T+1, 2*T+3, 7*T+1):
            for d in range(3, D+1, 2):
                assert primitive_weight(h, d) <= (1+F(10, D))*primitive_weight(T, d)
                lowcomparison += 1
    audit.update(exactFareySeparationBlocks=separation, exactPrimitiveWeights=weights,
                 exactLowDenominatorTransferCases=lowcomparison)

    # Core/shell integer bounds used in the restricted estimate, distinct from
    # evaluating its final generous upper on a test input.
    shellchecks = 0
    for L in (2, 4, 8, 16, 64, 1024):
        for M in range(1, 501):
            from math import isqrt
            s = isqrt(M)+(isqrt(M)**2 < M)
            R = L; near = []; middle = []; far = []
            while R <= 4*L*(M+1):
                if R <= s:
                    near.append(R)
                elif R <= L*s:
                    middle.append(R)
                else:
                    far.append(R)
                R *= 2
            assert sum(near) <= 2*s
            assert len(middle) <= (2*L-1).bit_length()
            assert s*s >= M and s <= 2*(isqrt(M)+1)
            shellchecks += 1
    audit['exactRestrictedShellBoundCases'] = shellchecks

    certificate = constant_certificate()
    assert certificate['status'] == 'PROVED_CONSTANT_CERTIFICATE'
    audit['constantCertificate'] = {k: str(v) if isinstance(v, F) else v for k, v in certificate.items()}
    scalars = 0
    delta = certificate['low_delta']
    for M in (0, 1, 10, 1 << 40, 1 << 100):
        for h in (3, 1 << 64, 1 << 128, 1 << 256):
            for m in (0, min(1, M), __import__('math').isqrt(M)):
                # Young written without square roots: use a perfect square M
                # where equality-in-form can be checked exactly.
                root = __import__('math').isqrt(M)
                assert (1 << 20)*h*root <= delta*F(M, 4)+(1 << 40)/delta*h*h
                scalars += 1
    audit['exactConstantAbsorptionCases'] = scalars

    # Coarea through each real full pass, all ranks on ONE input and ONE gap.
    coarea = commute = numeric = 0
    for n in range(2, 9):
        for x in permutations(range(n)):
            if n >= 8 and rng.randrange(40):
                continue
            moments = [binary_inventory(tuple(int(a >= tau) for a in x), 1)['moment'] for tau in range(1, n)]
            assert energy(x) == 2*sum(moments)
            coarea += 1
            for g in range(1, n):
                out = ordinary_word(x, (g,))[0]
                for tau in range(1, n):
                    binary = tuple(int(a >= tau) for a in x)
                    bysort = ordinary_word(binary, (g,))[0]
                    assert bysort == tuple(int(a >= tau) for a in out)
                    commute += 1
            for h in range(3, n//2+1):
                avg = F(sum(energy(ordinary_word(x, (g,))[0]) for g in range(h | 1, 2*h, 2)), band_count(h))
                assert avg <= numeric_drift_upper(energy(x), n, h)
                numeric += 1
    audit.update(exactNumericCoareaInputs=coarea, actualProjectionSortCommutation=commute,
                 exactNumericConstantDriftInputs=numeric)

    # Giant but explicitly defined ordinary binary inputs, with closed-form
    # chain counts crosschecked against literal instances first. No giant array.
    descriptors = 0
    for n in range(2, 100):
        x = (1,)*(n//2)+(0,)*(n-n//2)
        for g in range(1, min(n, 20)):
            before, after = reverse_binary_moment_after(n, g)
            data = binary_inventory(x, g)
            assert before == data['moment'] and after == data['post_moment']
            descriptors += 1
    giants = []
    for n, h in ((1 << 40, 3), (1 << 80, 64), (1 << 160, 1 << 8)):
        before = n*n//4
        after = F(sum(reverse_binary_moment_after(n, g)[1] for g in range(h | 1, 2*h, 2)), band_count(h))
        assert before > (1 << 50)*h*h*1024
        assert after <= binary_drift_upper(before, h) < before
        giants.append(dict(sizeBits=n.bit_length()-1, h=h, moment=str(before), meanAfter=str(after)))
    audit.update(independentDescriptorLiteralChecks=descriptors, strictGiantOrdinaryBinaryDescriptors=giants)

    unknown = primitive_energies({0: 1, -1: -1}, 1000000, work_limit=100)
    assert unknown['status'] == 'UNKNOWN' and unknown['values'] is None
    audit['actualUnknownBudgetChecks'] = 1
    Path('scratch-root-binary-large-sieve-drift-audit.json').write_text(
        json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == '__main__':
    main()
