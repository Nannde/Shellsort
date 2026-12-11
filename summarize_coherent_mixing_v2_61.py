"""Relabel and summarize the completed coherent-mixing audits.

The original audit's W fields are exact inversion spans S returned by `closed`,
not move counts. This v2 layer reports S and L separately without rerunning the
large samples, and checks mixer placement relative to the regular word.
"""
import hashlib, json
from pathlib import Path


def summarize(path):
    audit = json.loads(Path(path).read_text(encoding='utf-8'))
    rows = []
    for run in audit['runs']:
        bs = run['bands']; d = run['d']; mix_c = run['mix_c']
        placement = all(b['q_first'] < (b['m'] - mix_c) for b in bs) if mix_c is not None else True
        s_scaled = [b['W_regular'] / (b['m'] * b['r'] * d * d) for b in bs]
        l_scaled = [b['L_regular'] / (b['r'] * d * d) for b in bs]
        rows.append(dict(d=d, mode=run['mode'], seed=run['seed'], mix_c=mix_c,
            bands=len(bs), mixer_before_top_regular=placement,
            min_S_over_mrd2=min(s_scaled, default=None),
            mean_S_over_mrd2=(sum(s_scaled) / len(s_scaled) if s_scaled else None),
            min_L_over_rd2=min(l_scaled, default=None),
            mean_L_over_rd2=(sum(l_scaled) / len(l_scaled) if l_scaled else None),
            min_whole_energy_over_m2d3=min((b['energy_after_over_m2d3'] for b in bs), default=None),
            energy_nonincrease=run['energy_nonincrease']))
    return rows


def main():
    inputs = ['scratch-agent-coherent-mixing-d32-40-61.json',
              'scratch-agent-coherent-mixing-mode-61.json']
    rows = []
    for p in inputs: rows.extend(summarize(p))
    out = 'scratch-agent-coherent-mixing-v2-summary-61.json'
    audit = dict(finite_diagnostic_only=True,
        scope='conditional high-slice carried-source diagnostic only; no full-word upper/lower claim; older prefixes may be active',
        field_semantics=dict(original_W='exact inversion span S from closed, not move count',
            L='exact number of inversion moves from closed',
            reported_S_ratio='S/(m*r*d^2)', reported_L_ratio='L/(r*d^2)',
            whole_energy='sum(v^2)/(m^2*d^3)'),
        mixer_placement='For every mixed band, q_mix=m-c is asserted to lie below the first (largest) regular q; this uses the high-slice m/(2r)>c regime.',
        source_audits=inputs, rows=rows)
    Path(out).write_text(json.dumps(audit, indent=2), encoding='utf-8')
    print(json.dumps(dict(output=out, rows=len(rows), placement_failures=sum(not r['mixer_before_top_regular'] for r in rows),
        sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()), indent=2))


if __name__ == '__main__': main()
