"""Hidden-period obstruction for bounded odd-residue mixing sets."""
import hashlib, json
from pathlib import Path
from verify_agent_affine_closed_cost_61 import cycles_fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source


def one(d, M, residues, rounds=4):
    g=4; base=reflection_source(M,g); v=base*(d//g); E0=sum(x*x for x in v)
    for _ in range(rounds):
        for s in residues: v=cycles_fold(v,M-d+s)
    E1=sum(x*x for x in v)
    # True period remains four because each q is +/-1 modulo four.
    assert all(v[a]==v[a%g] for a in range(d))
    return dict(d=d,M=M,g=g,residues=residues,rounds=rounds,
        energy_ratio=E1/E0,energy_over_M2d3=E1/(M*M*d**3),
        initial_energy_over_M2d3=E0/(M*M*d**3))


def main():
    rows=[]
    for d in (8,16,32,64):
        for M in (1<<20,1<<24): rows.append(one(d,M,(3,5)))
    audit=dict(all_checks_passed=True,
      scope='single carried period-4 affine lift against residues {3,5}; no full-word upper/lower claim',
      obstruction='Every odd residue in {3,5} is +/-1 modulo hidden period 4, so bounded odd mixing does not force uniform contraction over all affine lifts.',
      rows=rows)
    out='scratch-agent-temporal-odd-residue-hidden-period-audit-61.json';Path(out).write_text(json.dumps(audit,indent=2))
    print(json.dumps(dict(output=out,rows=len(rows),min_ratio=min(r['energy_ratio'] for r in rows),
      sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':main()
