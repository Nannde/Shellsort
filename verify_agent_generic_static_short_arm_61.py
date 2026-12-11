"""Generic static odd-reflected short-arm audit.

These profiles are deliberately independent of the registered source orbit.  They
show that odd reflection, cyclic unimodality, retained anchor sortedness, small
trimmed core, and a copied rising core do not by themselves force a long falling
arm.  The missing state quantity is a cumulative rising-block range/slope floor.
"""
import hashlib, json
from pathlib import Path
from verify_agent_affine_coset_band_energy_61 import step
from verify_agent_affine_nested_anchor_search_61 import unimodal
from verify_agent_affine_nested_anchor_scan_61 import arm, rising, sublist, core_stats


def profile(d, t=2):
    C = d // 2 - 1
    fixed = [a for a in range(d) if (C - a - 1 - a) % d == 0]
    g = [t] * d
    g[fixed[0]] = -(d - 1) * t
    v = [0]
    for x in g[:-1]:
        v.append(v[-1] + x)
    assert sum(v) % d == 0
    v = [x - sum(v) // d for x in v]
    assert sum(v) == 0 and all(v[a] + v[(C - a) % d] == 0 for a in range(d))
    assert unimodal(v)
    return g, v, fixed[0]


def one(d):
    m = 8 * d; p = m + 1; q = p - d
    g, v, fixed = profile(d)
    before = core_stats(v, p)
    # p and q are the retained positive anchors; m-1 is the mandatory negative
    # anchor (it is -1 modulo d). Every anchor pass is inert on this profile.
    anchors = [p, q, m - 1, 2 * m - 1]
    anchor_rows = []
    for a in anchors:
        out, L, S, K = step(v, a)
        anchor_rows.append(dict(q=a, periodic_cost=L, span=S, state_same=(out == v), state=v[:]))
        assert out == v and L == 0 and S == 0
    out, L, S, K = step(v, q)
    after = core_stats(out, q)
    assert out == v and L == 0 and S == 0
    assert sublist(rising(v)[1:-1], rising(out)[1:-1])
    return dict(d=d, m=m, p=p, q=q, delta=p-q, fixed_negative_edge=fixed,
        gradients=g, state=v, output_state=out, before=before, after=after,
        rising_before=rising(v), rising_after=rising(out), previous_rising_copy=True,
        anchors=anchor_rows, arm_over_d=before['arm_over_d'], trimmed_length=before['trimmed_length'],
        rising_block_range=max(v) - min(v), rising_block_range_over_q=(max(v) - min(v)) / q,
        state_hash=hashlib.sha256(','.join(map(str, v)).encode()).hexdigest())


def main():
    rows = [one(d) for d in (8, 16, 32, 64)]
    audit = dict(finite_diagnostic_only=True,
        scope='generic static states; independent profiles are not one common input',
        conclusion='Short arm survives all listed static constraints; add a cumulative rising-block range/slope-floor quantity to exclude it.',
        rows=rows)
    out = 'scratch-agent-generic-static-short-arm-61.json'
    Path(out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(rows=[dict(d=r['d'], arm_over_d=r['arm_over_d'], C=r['before']['C'],
        q=r['q'], anchors_inert=all(a['state_same'] for a in r['anchors']),
        previous_rising_copy=r['previous_rising_copy'], rising_range=r['rising_block_range']) for r in rows],
        output=out, sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__':
    main()
