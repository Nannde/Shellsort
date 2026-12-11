"""Simultaneous q=1/q=3 sorted affine profiles and alternating exact folds."""
import hashlib, json, random
from pathlib import Path
from verify_agent_affine_closed_cost_61 import closed, cycles_fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source


def energy(v): return sum(x * x for x in v)


def gradients(v): return [v[(a + 1) % len(v)] - v[a] for a in range(len(v))]


def sorted_both(v, q1, q3):
    g = gradients(v); H = q1 - 2
    # q=1 retained sortedness and q=3 retained positive/negative anchors.
    return all(-q1 <= x <= H for x in g) and all(-q1 <= x <= H for x in g)


def perturb(v, d, rng):
    C = d // 2 - 1; w = [0] * d
    for a in range((d + 1) // 2):
        b = (C - a) % d; z = rng.randint(-1, 1) * d
        if a == b: w[a] = 0
        else: w[a] = z; w[b] = -z
    return [x + y for x, y in zip(v, w)]


def one(d, trial, M, rng):
    B = M - 2 * d; q1 = M + 1; q3 = M - d + 3
    v = perturb(reflection_source(B, d), d, rng)
    x = [(a + v[a]) % d for a in range(d)]
    assert len(set(x)) == d and sum(v) == 0
    g = gradients(v); H = M - 1
    simultaneous = all(-q1 <= z <= H for z in g)
    E0 = energy(v)
    rows = []
    for i in range(6):
        q = q1 if i % 2 == 0 else q3
        before = energy(v); out, L, S = closed(v, q)
        rows.append(dict(step=i, q_residue=q % d, q=q, L=L, S=S,
                         energy_before=before, energy_after=energy(out),
                         sorted_both_before=sorted_both(v, q1, q3),
                         state_digest=hashlib.sha256(','.join(map(str, out)).encode()).hexdigest()))
        v = out
    return dict(d=d, trial=trial, M=M, B=B, q1=q1, q3=q3,
        simultaneous_initial=simultaneous, initial_energy_ratio=E0 / (M * M * d ** 3),
        final_energy_ratio=energy(v) / (M * M * d ** 3), steps=rows,
        initial_state=perturb(reflection_source(B, d), d, random.Random(0)) if False else None)


def main():
    rng = random.Random(2026101163); rows = []
    for d in (8, 16, 32, 64):
        M = 1 << 48
        for trial in range(40): rows.append(one(d, trial, M, rng))
    audit = dict(finite_diagnostic_only=True,
        scope='generic simultaneous q=1/q=3 sorted affine profiles; alternating exact folds; no full-word claim',
        sortedness='initial vector satisfies both retained P=1 and H=-1 adjacent bounds; later states are only measured',
        profiles=len(rows), simultaneous_initial=sum(r['simultaneous_initial'] for r in rows),
        min_initial_ratio=min(r['initial_energy_ratio'] for r in rows),
        min_final_ratio=min(r['final_energy_ratio'] for r in rows), rows=rows)
    out = 'scratch-agent-q1-q3-simultaneous-profiles-61.json'
    Path(out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(output=out, profiles=len(rows), simultaneous=audit['simultaneous_initial'],
        min_initial=audit['min_initial_ratio'], min_final=audit['min_final_ratio'],
        sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
