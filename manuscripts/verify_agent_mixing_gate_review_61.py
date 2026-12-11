"""Small independent checks for MG1/MG2/MG7-MG8 scope and formulas."""
from fractions import Fraction as F
from math import gcd
import hashlib, json, random
from pathlib import Path
from verify_agent_affine_closed_cost_61 import cycles_fold
from verify_agent_affine_mixing_gate_61 import fold_with_ties, triangle, energy, asymmetric, gap_three
from verify_agent_affine_nested_anchor_search_61 import reflection_source
from verify_agent_q1_q3_simultaneous_profiles_61 import gradients


def mg1_random(rng, trials=1200):
    checks = 0; max_ratio = F(0)
    for d in range(4, 33, 4):
        for _ in range(trials // 8):
            q = rng.choice([x for x in range(1, 4 * d) if gcd(x, d) == 1])
            v = [F(rng.randint(-20, 20)) for _ in range(d)]
            # Equal period sums keep the conserved selector comparison in the
            # scope used by the protected finite-interval proof.
            u = v[:]
            for a in range(d - 1): u[a] += rng.randint(-7, 7)
            u[-1] = sum(v) - sum(u[:-1])
            dv = max(abs(x - y) for x, y in zip(v, u))
            if dv == 0: continue
            sv, su = fold_with_ties(v, q), fold_with_ties(u, q)
            ratio = max(abs(x - y) for x, y in zip(sv, su)) / dv
            assert ratio <= 1
            max_ratio = max(max_ratio, ratio); checks += 1
    return checks, max_ratio


def mg2_exact():
    checks = 0
    for d in [4, 8, 16, 32, 64, 128]:
        for s in range(1, d, 2):
            q = (1 << 36) - d + s; v = triangle(d, q); out = fold_with_ties(v, q)
            g = max(gcd(s - 1, d), gcd(s + 1, d))
            assert energy(v) == F(q * q * d * (d * d - 4), 48)
            assert energy(out) == F(q * q * d * (g * g - 4), 48)
            checks += 1
    return checks


def mg7_mg8_exact():
    rows = []; M = 1 << 96
    for d in [512, 1024]:
        for frac in [F(1, 3), F(3, 8), F(2, 5), F(9, 20), F(49, 100)]:
            L = int(d * frac) | 1; v = asymmetric(d, M, L)
            if v is None: continue
            q, P, H = M - d + 3, M + 8 * d + 1, M - 1
            ratio = gap_three(v, q, P, H)
            assert energy(v) >= F(M * M * d ** 3, 128)
            assert max(P, H, q) <= F(17 * M, 16)
            assert 8 * energy(cycles_fold(v, q)) <= 7 * energy(v)
            rows.append(dict(d=d, L=L, ratio=str(ratio)))
    return rows


def main():
    rng = random.Random(2026101171)
    m1, max_ratio = mg1_random(rng); m2 = mg2_exact(); m78 = mg7_mg8_exact()
    audit = dict(all_checks_passed=True, seed=2026101171,
        MG1=dict(tested_equal_period_sum=True, checks=m1, maximum_ratio=str(max_ratio),
                 scope='audit coverage used equal period sums; MG1 itself is expected to extend to independent conserved sums via finite-window order-statistic nonexpansiveness plus translation equivariance, but this audit does not prove that extension'),
        MG2=dict(exact_identity_checks=m2, scope='dyadic d and odd unit residues; ties allowed'),
        MG7_MG8=dict(exact_asymmetric_checks=len(m78), rows=m78,
            scope='conditional q=3 output gate under retained P/H sortedness and E_in>=M^2 d^3/128; not an all-input statement'),
        caveats=['The MG1 audit samples equal-sum pairs only; this is coverage, not a theorem requirement. Independent conserved sums require the finite-window alignment/translation step to be written explicitly.',
                 'MG6 occupation-measure proof must account for plateaus and repeated traversals; the extremal triangle is the equality case.',
                 'MG8 applies only under its explicit energy and scale premises.'])
    out = 'scratch-agent-mixing-gate-review-audit-61.json'
    Path(out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(output=out, MG1_checks=m1, MG2_checks=m2, MG78_checks=len(m78),
        sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
