"""Finite coherent-mode experiment with one non-+-1 mixing gap per band.

The source state is carried continuously across bands.  Reflection, unimodality,
and source-orbit identities are deliberately not assumed after the mixing gap.
This is a diagnostic for possible escape modes, not a whole-input upper bound.
"""
import argparse, hashlib, json, math, random
from pathlib import Path
from verify_agent_affine_closed_cost_61 import closed
from verify_agent_affine_coset_band_energy_61 import registered_r
from verify_agent_affine_nested_anchor_search_61 import reflection_source, allowed


def choose_index(mode, j, count, rng):
    if mode == 'midpoint': return count // 2
    if mode == 'random': return rng.randrange(count)
    if mode == 'alternating': return 0 if j % 2 else count - 1
    raise ValueError(mode)


def digest(v):
    return hashlib.sha256(','.join(map(str, v)).encode()).hexdigest()


def run(k, d, mode, seed, mix_c=None, maxbands=40):
    v = reflection_source(1 << k, d); rng = random.Random(seed)
    bands = []; total_W = 0; total_mix_W = 0; energy_nonincrease = True
    exponents = list(range(k, 6, -1))[:maxbands]
    for exponent in exponents:
        m = 1 << exponent; r = registered_r(m)
        if m < 4 * r * d: break
        M2 = m * m * d ** 3; E_before = sum(x * x for x in v)
        operations = []
        v, L, S = closed(v, m - 1); operations.append(dict(kind='negative_anchor', q=m - 1, L=L, W=S))
        mix = None
        if mix_c is not None:
            g = m - mix_c
            # For all tested d and c, g mod d is neither +1 nor -1.
            assert g > 0 and g % d not in (1, d - 1)
            v, Lg, Sg = closed(v, g)
            mix = dict(q=g, residue=g % d, L=Lg, W=Sg)
            operations.append(dict(kind='mixing_gap', **mix)); total_mix_W += Sg
        W_regular = 0; L_regular = 0
        qs = []
        for j in range(r - 1, -1, -1):
            first, count = allowed(m, r, d, j); ix = choose_index(mode, j, count, rng)
            q = first + d * ix
            v, Lq, Sq = closed(v, q)
            qs.append(q); L_regular += Lq; W_regular += Sq
            operations.append(dict(kind='regular', j=j, q=q, index=ix, count=count, L=Lq, W=Sq))
        E_after = sum(x * x for x in v)
        energy_nonincrease = energy_nonincrease and E_after <= E_before
        total_W += W_regular
        bands.append(dict(exponent=exponent, m=m, r=r, mix_c=mix_c, mix=m,
            W_regular=W_regular, L_regular=L_regular,
            W_all=sum(z['W'] for z in operations), L_all=sum(z['L'] for z in operations),
            regular_W_over_rd2=W_regular / (r * d * d),
            all_W_over_rd2=sum(z['W'] for z in operations) / (r * d * d),
            regular_W_over_mrd2=W_regular / (m * r * d * d),
            all_W_over_mrd2=sum(z['W'] for z in operations) / (m * r * d * d),
            energy_before_over_m2d3=E_before / M2,
            energy_after_over_m2d3=E_after / M2,
            energy_drop=E_before - E_after,
            q_first=qs[0], q_last=qs[-1], state_digest=digest(v),
            operation_count=len(operations)))
    return dict(k=k, d=d, mode=mode, seed=seed, mix_c=mix_c, bands=bands,
        total_regular_W=total_W, total_mixing_W=total_mix_W,
        mean_regular_W_over_rd2=(sum(b['regular_W_over_rd2'] for b in bands) / len(bands) if bands else None),
        mean_all_W_over_rd2=(sum(b['all_W_over_rd2'] for b in bands) / len(bands) if bands else None),
        minimum_regular_W_over_rd2=min((b['regular_W_over_rd2'] for b in bands), default=None),
        minimum_all_W_over_rd2=min((b['all_W_over_rd2'] for b in bands), default=None),
        minimum_regular_W_over_mrd2=min((b['regular_W_over_mrd2'] for b in bands), default=None),
        minimum_energy_after_over_m2d3=min((b['energy_after_over_m2d3'] for b in bands), default=None),
        energy_nonincrease=energy_nonincrease,
        final_state_digest=(bands[-1]['state_digest'] if bands else digest(v)),
        chain_digest=hashlib.sha256(''.join(b['state_digest'] for b in bands).encode()).hexdigest())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--k', type=int, default=192)
    ap.add_argument('--bands', type=int, default=40); ap.add_argument('--random-seeds', type=int, default=2)
    ap.add_argument('--ds', default='16,32,64'); ap.add_argument('--out', default='scratch-agent-coherent-mixing-mode-61.json')
    args = ap.parse_args(); runs = []
    cs_by_d = {16: (2, 3, 7, 9), 32: (2, 3, 15, 17), 64: (2, 3, 31, 33)}
    for d in [int(x) for x in args.ds.split(',') if x]:
        for mode in ('midpoint', 'random'):
            seeds = [610900 + d] if mode == 'midpoint' else [610900 + d * 17 + i for i in range(args.random_seeds)]
            for seed in seeds:
                # Baseline and each requested one-gap coherent mode use the
                # same seed and regular word for a direct comparison.
                runs.append(run(args.k, d, mode, seed, None, args.bands))
                for c in cs_by_d[d]: runs.append(run(args.k, d, mode, seed, c, args.bands))
    audit = dict(finite_diagnostic_only=True,
        scope='single carried reflected source; one legal non-+-1 gap per band; no reflection/unimodality assumption after mixing; no whole-input upper claim',
        parameters=dict(k=args.k, bands=args.bands, ds=args.ds, random_seeds=args.random_seeds), runs=runs)
    Path(args.out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    summary = [dict(d=z['d'], mode=z['mode'], seed=z['seed'], mix_c=z['mix_c'], bands=len(z['bands']),
        min_regular=z['minimum_regular_W_over_rd2'], min_all=z['minimum_all_W_over_rd2'],
        min_regular_scaled=z['minimum_regular_W_over_mrd2'],
        mean_regular=z['mean_regular_W_over_rd2'], mean_all=z['mean_all_W_over_rd2'],
        min_energy=z['minimum_energy_after_over_m2d3'], energy_nonincrease=z['energy_nonincrease']) for z in runs]
    print(json.dumps(dict(summary=summary, output=args.out,
        sha256=hashlib.sha256(Path(args.out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
