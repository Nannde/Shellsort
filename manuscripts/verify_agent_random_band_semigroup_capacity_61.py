"""Exact integer checks of the constants in the asymptotic capacity proof."""
import json
import math
from pathlib import Path


def r_at_exponent(j):
    L = j*math.log(2)
    return math.ceil(max(128,16*L/math.log(L)))


def main():
    rows = []
    bands = 0
    for A in (1024,2048,4096,8192):
        K = A//100
        sizes = {j:r_at_exponent(j) for j in range(A//2,A+1)}
        R = sum(sizes.values())
        rmin = min(sizes.values())
        rmax = max(sizes.values())
        for j,r in sizes.items():
            assert r <= (1 << (j-2))
            relevant = range(j,min(A,j+(2*K).bit_length())+1)
            p = sum(sizes[h]+3 for h in relevant)
            assert p <= 128*A
            assert r+3 <= 24*A/math.log(A)
            bands += 1
        combinations = math.comb(128*A+K,K)
        # Exact form of binom <=2^(0.16 A), leaving margin below 2^(A/4).
        assert combinations**25 < (1 << (4*A))
        union_numerator = 4*K*R*combinations
        # Exact sufficient bound for all high random targets: <2^(-A/8).
        assert union_numerator < (1 << (3*A//8))
        # High phase-validity union bound is below 1/4, with exact integers.
        numerator = A*rmax*7**rmin
        denominator = 8**rmin
        assert 8*numerator < denominator
        assert 8*A < (1 << (2*A))
        rows.append(dict(A=A,K=K,high_random_labels=R,
                         minimum_phase_size=rmin,maximum_phase_size=rmax,
                         worst_multiset_count_bits=combinations.bit_length(),
                         capacity_failure_upper_exponent=-A//8,
                         exact_integer_checks_passed=True))
    summary = dict(exact_asymptotic_parameter_cases=len(rows),
                   high_band_generator_checks=bands,all_checks_passed=True)
    Path('scratch-agent-random-band-semigroup-capacity-audit-61.json').write_text(json.dumps(dict(summary,parameters=rows),indent=2),encoding='utf-8')
    print(json.dumps(summary))
    print(json.dumps(rows))


if __name__ == '__main__':
    main()
