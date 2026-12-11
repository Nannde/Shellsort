"""Paid literal scattered seed acquisition, with exact shared parent closure."""
from pathlib import Path
import json
from scratch_root_oct27_interleaved_geometric_acquisition import adjoin,basis_energy


def compile_targets(h,targets):
    H=1<<h;w=[r*(H+1) for r in range(H)];word=[]
    def acquire(g):
        nonlocal w
        if g>=w[g%H]:return
        acquire(2*g);acquire(3*g)
        if g>=w[g%H]:return
        assert 2*g>=w[2*g%H] and 3*g>=w[3*g%H]
        word.append(g);w=adjoin(w,g,H)
    for v in targets:acquire(H+(1<<v))
    energy,gs=basis_energy(w,H)
    return {'h':h,'targets':targets,'passes':len(word),'word':word,
            'four_variance':energy,'basis':gs,'conductor':max(w)-H+1}


def main():
    rows=[]
    for h in (6,8,10,12,14):
        step=max(2,h.bit_length());targets=sorted(set(range(0,h,step))|{h-1})
        for order in (targets,targets[::-1]):
            r=compile_targets(h,order);rows.append(r)
            print(json.dumps({k:v for k,v in r.items() if k!='word'}),flush=True)
    Path(__file__).with_name('scratch-root-oct27-scattered-seed-probe-lab.json').write_text(json.dumps({'rows':rows,'scope':'All requested near-H seeds are actually parent-compiled; pass counts include shared ancestors. Finite diagnostics, no asymptotic claim.'},indent=2),encoding='utf8')


if __name__=='__main__':main()
