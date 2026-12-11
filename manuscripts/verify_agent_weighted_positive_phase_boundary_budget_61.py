"""Independent weighted boundary-budget algebra audit; no frozen input needed."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parent
NOTE = ROOT / 'scratch-agent-weighted-positive-phase-boundary-budget-61.md'
SCRIPT = Path(__file__).resolve()
AUDIT = ROOT / 'scratch-agent-weighted-positive-phase-boundary-budget-audit-61.json'


def ceildiv(n, d):
    return (n + d - 1) // d


def exact_cases():
    rng = random.Random(611011)
    identities = anchor_checks = 0
    max_ratio = F(0)
    rows = []
    for case in range(800):
        S = 1 << rng.randrange(5, 13)
        b = rng.randrange(0, 6)
        N = (1 << (b + 1)) * S + rng.randrange(0, S)
        R = F(N, S)
        g = rng.randrange(3, S + 1, 2)
        lam = rng.randrange(1, g)
        C = S % g
        u = lam * (S // g)
        assert 1 <= u < S
        bands = []
        for k in range(b + 1):
            lo, hi = (1 << k) * S, (1 << (k + 1)) * S
            bands.append(rng.sample(range(lo, hi), rng.randrange(1, min(17, hi-lo))))
        Z = sum(F(1, (1 << k) * (k + 1)**2) for k in range(b + 1))
        assert 1 <= Z <= 2
        weights = [F(1, (1 << k) * (k + 1)**2) / Z for k in range(b + 1)]
        assert sum(weights) == 1
        rstar = min(map(len, bands))
        H = 0
        moment_phase = moment_residual = F(0)
        Hks = []
        for k, gaps in enumerate(bands):
            hk = A = squares = 0
            vsquares = F(0)
            for v in gaps:
                a = lam * v % g
                ell = (lam * v - a) // g
                assert F(u*v, S) == ell + F(a, g) - F(lam*C*v, g*S)
                assert v < N
                width = ceildiv(N, v) - 1
                assert 2 * v * width >= N
                hk += a * width
                A += a
                squares += a*a
                vsquares += F(v*v, S*S)
                identities += 1
            assert A <= F((1 << (k + 2)) * hk, 1) / R
            assert squares <= A*A
            H += hk
            Hks.append(hk)
            moment_phase += weights[k] * F(squares, len(gaps)*g*g)
            moment_residual += weights[k] * F(lam*C, g)**2 * vsquares/len(gaps)
        assert sum(h*h for h in Hks) <= H*H
        first = F(320*(1 << b), rstar) * F(H, g)**2 / (R*R)
        second = F(160*(1 << b)) * F(lam*C, g)**2
        # 2*pi^2 <20: the exact rational 20-moment majorant is audited.
        assert 20*moment_phase <= first
        assert 20*moment_residual <= second
        majorant = 20*(moment_phase + moment_residual)
        if first + second:
            max_ratio = max(max_ratio, majorant/(first + second))
        if C >= 2 and lam*C < g:
            v0 = S-1
            a0 = lam*v0 % g
            assert a0 == lam*(C-1)
            anchor_width = a0*(ceildiv(N, v0)-1)
            Htotal = H + anchor_width
            assert Htotal >= F(lam*C, 4)*R
            assert F(lam*C, g) <= 4*F(Htotal, g)/R
            anchor_checks += 1
        if case < 5:
            rows.append(dict(S=S, N=N, b=b, g=g, frequency=lam,
                             remainder=C, character=u, rstar=rstar, H=H))
    return dict(cases=800, exact_character_identities=identities,
                applicable_negative_anchor_checks=anchor_checks,
                maximum_rational_majorant_ratio=str(max_ratio),
                representative_algebra_cases=rows,
                small_cases_registered_cutoff_eligibility_claimed=False)


def clearing_cases():
    pairs = [(1, 3), (2, 5), (24, 45), (840, 3003)]
    rows = []
    checks = 0
    for lam, C0 in pairs:
        m0 = next(m for m in range(32, 2048)
                  if 640*lam*lam*C0*C0*m**3 <= 1 << m
                  and m*C0 < (1 << m)-C0 and lam < (1 << m)-C0
                  and C0 <= 1 << (m-1))
        for m in range(m0, m0+101):
            g = (1 << m)-C0
            assert 640*lam*lam*C0*C0*m**3 <= 1 << m
            assert m*C0 < g and lam < g and C0 <= 1 << (m-1)
            assert 2*m**3 >= (m+1)**3  # monotonic 2^m/m^3 beyond here
            assert m*m + (1 << m) + m < 1 << (m+1)
            assert m*m >= 16*(m+1)
            bound = F(320*lam*lam*C0*C0*m**3, 1 << (2*m))
            assert bound <= F(1, 1 << (m+1))
            # Abstract fitting j,b: no fabricated n or cutoff eligibility.
            for j in range(m.bit_length()):
                if (1 << j) >= m:
                    continue
                Cj = (1 << j)*C0
                assert Cj < g
                for b in range(m.bit_length()):
                    if (1 << (b+1)) >= m:
                        continue
                    residual = 160*(1 << b)*F(lam*Cj, g)**2
                    assert residual <= F(80*lam*lam*C0*C0*m**3, g*g)
                    assert residual <= F(1, 1 << (m+1))
                    checks += 1
        rows.append(dict(frequency=lam, fixed_C=C0, sufficient_first_m=m0,
                         m_rows=101, actual_fitting_cutoff_window_asserted=False))
    return dict(fixed_clearing_pairs=rows, abstract_fitting_residual_checks=checks)


def registered_scale_checks():
    with localcontext() as ctx:
        ctx.prec = 90
        ln2 = Decimal(2).ln()
        ln5 = Decimal(5).ln()
        log_lower64 = None
        floors = []
        for ti in range(64, 129):
            t = Decimal(ti)
            b = int(t/(4*ln2))
            assert t/4-ln2 < Decimal(b)*ln2 <= t/4
            log_r = Decimal(64).ln() + t*t/4 - 2*t.ln()
            log_delta = -t
            log_fit_R = (b+1)*ln2
            log_budget = log_fit_R + (log_r+log_delta-Decimal(640).ln()-b*ln2)/2
            log_simple = t*t/8-3*t/8-t.ln()-ln5/2
            assert log_budget >= log_simple
            assert log_simple > 0
            assert t/4-Decimal(3)/8-1/t > 0
            # The anchor-only lower bound at minimal fitting decays.
            log_anchor_bound = log_fit_R + (log_delta-b*ln2-
                                (Decimal(2560)+Decimal(320)/log_r.exp()).ln())/2
            assert log_anchor_bound < 0
            if ti == 64:
                log_lower64 = str(log_simple)
            if ti in (64, 96, 128):
                floors.append(dict(t=ti, b=b, log_restricted_H_over_g=str(log_simple),
                                  log_coarse_anchor_only_H_over_g=str(log_anchor_bound)))
        return dict(decimal_precision=90, checked_t_values=65,
                    logarithm_of_restricted_budget_lower_at_t64=log_lower64,
                    representative_registered_scales=floors,
                    finite_scale_calculation_is_not_a_cutoff_eligibility_certificate=True)


def main():
    audit = dict(note=NOTE.name, verifier=SCRIPT.name,
                 scope='Restricted analytic budget lemma, not sorting cost or changed support',
                 uses_sparse_boundary_invariance=False,
                 exact_algebra=exact_cases(), arithmetic_residual=clearing_cases(),
                 registered_profile=registered_scale_checks(),
                 note_sha256=hashlib.sha256(NOTE.read_bytes()).hexdigest().upper(),
                 verifier_sha256=hashlib.sha256(SCRIPT.read_bytes()).hexdigest().upper(),
                 all_checks_passed=True)
    AUDIT.write_text(json.dumps(audit, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(audit, indent=2))


if __name__ == '__main__':
    main()
