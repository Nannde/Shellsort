"""Complete exact arithmetic row prices, with actual prefix orders acquired.

No input costs are sampled here. Each price is a conservative uniform
all-input certificate, NOT an attained worst-case cost.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from scratch_root_oct27_selective_fold_compilation import load,select
from scratch_root_oct27_interleaved_geometric_acquisition import adjoin,basis_energy


def stock(w,H):
    energy,_=basis_energy(w,H)
    genus=sum((x-r)//H for r,x in enumerate(w))
    green=F(sum(w[r]*w[-r%H] for r in range(H)),2*H)-F(H*H-1,12)
    return min(F(energy,4),F(genus*genus),green)


def main():
    op=load('op','scratch-agent-oct27-global-build-odd-parent-geometric-package.py')
    results=[]
    for h,t in ((4,3),(6,3),(8,3),(10,3),(10,4),(12,4)):
        pg=op.construct(h,t);H=1<<h;w=[r*(H+1) for r in range(H)];rows=[]
        for j in range(pg['J']):
            V=stock(w,H);mods=pg['modules'][h*j:h*(j+1)];gaps=[];caps=[]
            pruned=0
            for g,_,_,_,kernel in mods:
                gaps.append(g);caps.append(sum(m*g<w[m*g%H] for m in range(1,pg['ell'],2)))
                for z in kernel:
                    if z<w[z%H]:w=adjoin(w,z,H);pruned+=1
                assert g>=w[g%H]
            # All kernels end at direct macros. Caps/next-row stock therefore
            # apply equally to each selected exact implementation.
            cost,S,b=min((select(gaps,caps,pg['a'],V,b,True)[0],select(gaps,caps,pg['a'],V,b,True)[1],b) for b in range(2*h+7))
            hole=F(sum(caps)+2*h);compiled=F(3*pruned)
            rows.append({'row':j+1,'entry_variance':str(V),'caps':caps,
                         'selective_price':str(cost),'compiled_indices':list(S),'packet_log2_width':b,
                         'direct_hole_price':str(hole),'pruned_compiled_price':str(compiled),
                         'best_uniform_price':str(min(cost,hole,compiled))})
        result={'h':h,'t':t,'rows':rows,'best_total_per_key':str(sum(F(r['best_uniform_price']) for r in rows))}
        results.append(result);print(json.dumps(result),flush=True)
    Path(__file__).with_name('scratch-root-oct27-selective-op-price-probe.json').write_text(json.dumps({'results':results,'scope':'Exact uniform row certificate comparison, including coarse term; no asserted asymptotic improvement or attained worst inputs.'},indent=2),encoding='utf8')


if __name__=='__main__':main()
