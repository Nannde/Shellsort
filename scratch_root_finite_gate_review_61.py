"""Review the finite retained-mixing semigroup gate and its scope."""
import hashlib, json
from pathlib import Path
from verify_root_finite_retained_mixing_cost_gate import sorted_at, inversion_offsets


def witness():
    d, M, p, h, q = 16, 512, 513, 499, 481
    target = 3 * q; reachable = [False] * (target + 1); reachable[0] = True
    for i in range(target + 1):
        if reachable[i]:
            for g in (p, h):
                if i + g <= target: reachable[i + g] = True
    x = [int(z) for z in reachable]
    offsets, inv = inversion_offsets(x, q)
    assert sorted_at(x, p) and sorted_at(x, h) and not sorted_at(x, d)
    assert x[0] == 1 and x[target] == 0 and 3 in offsets
    assert 3 * q - h >= 2 * (p - q)
    return dict(d=d, M=M, p=p, h=h, q=q, n=len(x), offsets=sorted(offsets), inversions=inv,
                sorted_d=sorted_at(x, d), sorted_p=sorted_at(x, p), sorted_h=sorted_at(x, h))


def main():
    source = json.loads(Path('scratch-root-finite-retained-mixing-cost-gate-audit.json').read_text())
    assert source['all_checks_passed']
    c = source['counts']
    assert c == dict(binary_fine_arrays=2401, random_fine_passes=720, coarse_finite_arrays=72,
                     mixed_bands=48, general_residue_finite_arrays=100, missing_d_witnesses=1)
    # Algebraic constants used by the finite semigroup certificate.
    constants = dict(coarse_A_lower='7M/16', coarse_delta_upper='9M/16',
                     coarse_offsets=[1, 2, 4, 5, 8], fine_offsets=[1, 2],
                     fine_moves_per_pass=2, coarse_moves_per_pass=5,
                     mixer_or_negative_moves_bound='(3d-1)N',
                     mixed_band_moves_bound='N(2r+6d)',
                     mixed_band_comparisons_bound='N(3r+6d+4)')
    # The finite theorem's actual premise is simultaneous d,p,h sortedness;
    # arbitrary permutations are outside it, as the explicit witness confirms.
    w = witness()
    review = dict(all_checks_passed=True, source_audit='scratch-root-finite-retained-mixing-cost-gate-audit.json',
        source_counts=c, constants=constants, missing_d_witness=w,
        scope_review=['The certificate is for finite arrays already sorted at d,p,h.',
                      'A complete initial d-pass is not free for arbitrary permutations.',
                      'The mixed-band estimate is for an explicitly aligned high subword.',
                      'The original nested word tail and arbitrary prefixes are outside the proved class.',
                      'Comparison bounds use comparisons<=moves+N per pass and account for divisible-anchor scans.'])
    out = 'scratch-root-finite-gate-review-audit-61.json'
    Path(out).write_text(json.dumps(review, indent=2), encoding='utf-8')
    print(json.dumps(dict(output=out, counts=c, witness_offset=w['offsets'],
        sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
