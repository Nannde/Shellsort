"""Detailed finite scan of registered reflected affine trajectories.

Independent diagnostic: records exact vectors at mandatory negative anchors and
regular positive checkpoints, arm/core/slack statistics, and mirrored rising-core
copy checks. It makes no asymptotic claim and does not splice profiles.
"""
import argparse, hashlib, json, random
from pathlib import Path
from verify_agent_affine_nested_anchor_search_61 import reflection_source, allowed, unimodal
from verify_agent_affine_coset_band_energy_61 import registered_r, step


def arm(v):
    d = len(v)
    hi, lo = max(v), min(v)
    if hi == lo:
        return []
    for a in range(d):
        if v[a] == hi and v[(a + 1) % d] < hi:
            e, z = [], a
            while len(e) < d:
                e.append(v[(z + 1) % d] - v[z]); z = (z + 1) % d
                if v[z] == lo:
                    break
            if e and e[0] < 0 and e[-1] < 0 and all(x <= 0 for x in e):
                return e
    return []


def rising(v):
    return arm([-x for x in v])


def sublist(old, new):
    return any(old[j:j + len(new)] == new for j in range(len(old) - len(new) + 1))


def core_stats(v, q):
    e = arm(v); L = len(e)
    return dict(arm_edges=L, arm_over_d=L / len(v), trimmed_length=max(0, L - 2),
                S=sum(q + x for x in e), C=sum(q + x for x in e[1:-1]) if L > 2 else 0,
                range=-sum(e), gradients=e)


def rise_core(v):
    e = rising(v)
    return dict(length=len(e), trimmed_length=max(0, len(e) - 2), gradients=e,
                copied_signature=hashlib.sha256(','.join(map(str, e[1:-1])).encode()).hexdigest())


def digest(v):
    return hashlib.sha256(','.join(map(str, v)).encode()).hexdigest()


def choose_index(mode, j, count, rng):
    if mode == 'central': return count // 2
    if mode == 'random': return rng.randrange(count)
    if mode == 'alternating': return 0 if j % 2 else count - 1
    raise ValueError(mode)


def scan(k, d, mode, seed):
    m0 = 1 << k; v = reflection_source(m0, d); rng = random.Random(seed)
    Cidx = d // 2 - 1; bands = []; total_L = 0
    for exponent in range(k, 6, -1):
        m = 1 << exponent; r = registered_r(m)
        # The source's registered phase count is fixed independently of d.
        # `allowed` itself certifies that every regular band has an admissible
        # d-spaced choice; no extra r>=8d filter is needed for this scan.
        if m < 4 * r * d:
            break
        old_state = v[:]; old_stats = core_stats(old_state, m - 1)
        old_rise = rise_core(old_state)
        neg_state, negL, negS, negK = step(old_state, m - 1)
        assert all(neg_state[a] + neg_state[(Cidx - a) % d] == 0 for a in range(d))
        neg_stats = core_stats(neg_state, m - 1); neg_rise = rise_core(neg_state)
        copied_prev_rise = sublist(old_rise['gradients'][1:-1], neg_rise['gradients'][1:-1])
        copied_prev_fall = sublist(old_stats['gradients'][1:-1], neg_stats['gradients'][1:-1])
        checkpoints = []; v = neg_state; p = m - 1; total_band_L = negL
        for j in range(r - 1, -1, -1):
            first, count = allowed(m, r, d, j); ix = choose_index(mode, j, count, rng)
            q = first + d * ix; delta = p - q; pre = v[:]
            pre_stats, pre_rise = core_stats(pre, p), rise_core(pre)
            out, L, S, K = step(pre, q)
            post_stats, post_rise = core_stats(out, q), rise_core(out)
            assert all(out[a] + out[(Cidx - a) % d] == 0 for a in range(d)) and unimodal(out)
            checkpoints.append(dict(j=j, q=q, index=ix, admissible_first=first,
                admissible_count=count, delta=delta, step_L=L, step_S=S, step_K=K,
                entry=pre_stats, exit=post_stats, entry_rising=pre_rise, exit_rising=post_rise,
                previous_rising_copy=sublist(pre_rise['gradients'][1:-1], post_rise['gradients'][1:-1]),
                pre_state=pre, post_state=out[:], pre_digest=digest(pre), post_digest=digest(out)))
            total_band_L += L; total_L += L; v, p = out, q
        assert all(step(v, q0)[1] == 0 for q0 in (3 * m // 4, m // 2))
        bands.append(dict(exponent=exponent, m=m, r=r, old_anchor_q=m - 1,
            old_anchor_state=old_state, old_anchor_digest=digest(old_state),
            negative_anchor_state=neg_state, negative_anchor_digest=digest(neg_state),
            old_anchor_stats=old_stats, negative_anchor_stats=neg_stats,
            old_anchor_rising=old_rise, negative_anchor_rising=neg_rise,
            previous_rising_core_copy=bool(copied_prev_rise),
            previous_falling_core_copy=bool(copied_prev_fall), checkpoints=checkpoints,
            total_band_L=total_band_L, exit_state=v[:], exit_digest=digest(v),
            exit_stats=core_stats(v, p), exit_rising=rise_core(v)))
    return dict(k=k, d=d, mode=mode, seed=seed, reflection_source=True, bands=bands,
                total_regular_L=total_L,
                all_negative_anchor_rising_copies=all(z['previous_rising_core_copy'] for z in bands),
                all_negative_anchor_falling_copies=all(z['previous_falling_core_copy'] for z in bands),
                all_regular_previous_rising_copies=all(c['previous_rising_copy'] for b in bands for c in b['checkpoints']),
                regular_previous_rising_copy_count=sum(c['previous_rising_copy'] for b in bands for c in b['checkpoints']),
                regular_checkpoint_count=sum(len(b['checkpoints']) for b in bands),
                minimum_checkpoint_arm_over_d=min((c['exit']['arm_over_d'] for b in bands for c in b['checkpoints']), default=None),
                minimum_checkpoint_trimmed_length=min((c['exit']['trimmed_length'] for b in bands for c in b['checkpoints']), default=None),
                minimum_band_L_over_rd2=min((b['total_band_L'] / (b['r'] * d * d) for b in bands), default=None),
                state_hash=hashlib.sha256(''.join(z['exit_digest'] for z in bands).encode()).hexdigest())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--k', type=int, default=32)
    ap.add_argument('--ds', default='16,32,64,128'); ap.add_argument('--random-seeds', type=int, default=2)
    ap.add_argument('--out', default='scratch-agent-affine-nested-anchor-scan-61.json'); args = ap.parse_args()
    runs = []
    for d in [int(x) for x in args.ds.split(',') if x]:
        for mode in ('central', 'alternating'):
            runs.append(scan(args.k, d, mode, 610611 + d))
        for seed in range(args.random_seeds):
            runs.append(scan(args.k, d, 'random', 610700 + d * 31 + seed))
    audit = dict(finite_diagnostic_only=True,
        scope='faithful reflected source orbit; no cross-band profile splicing; generic static states separate',
        parameters=dict(k=args.k, ds=args.ds, random_seeds=args.random_seeds), runs=runs)
    Path(args.out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    summary = [dict(d=z['d'], mode=z['mode'], seed=z['seed'], bands=len(z['bands']),
        min_arm_over_d=z['minimum_checkpoint_arm_over_d'], min_trimmed=z['minimum_checkpoint_trimmed_length'],
        min_band_L_over_rd2=z['minimum_band_L_over_rd2'], all_rise_copy=z['all_negative_anchor_rising_copies'],
        all_fall_copy=z['all_negative_anchor_falling_copies'],
        all_regular_rise_copy=z['all_regular_previous_rising_copies']) for z in runs]
    print(json.dumps(dict(summary=summary, output=args.out,
        sha256=hashlib.sha256(Path(args.out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__':
    main()
