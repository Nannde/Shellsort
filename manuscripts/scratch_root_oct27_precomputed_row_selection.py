"""Deterministic pre-input row selection for the fully paid IGA prefix.

Selection sees exact integer semigroups only, never input permutations.
Finite diagnostic, not a claimed asymptotic optimization theorem.
"""
from pathlib import Path
from random import Random
import json
from scratch_root_oct27_interleaved_geometric_acquisition import adjoin,basis_energy,construct,verify


def advance(w,H,c):
    w=w[:];word=[];h=H.bit_length()-1
    for v in range(h-1,-1,-1):
        r=c*(1<<v)%H
        need=max(1,(w[2*r%H]+1)//2,(w[3*r%H]+2)//3)
        g=r+max(0,(need-r+H-1)//H)*H
        assert 2*g>=w[2*g%H] and 3*g>=w[3*g%H]
        if g<w[r]:word.append(g);w=adjoin(w,g,H)
    return w,word


def choose(h,preseed_levels):
    H=1<<h;t=max(3,h.bit_length());base=construct(h,t,1,preseed_levels)
    word=base['word'][:base['preseed_passes']]
    w=[r*(H+1) for r in range(H)]
    for g in word:w=adjoin(w,g,H)
    c=1;rows=[];random=Random(271034+h)
    for j in range(base['nominal_rows']):
        candidates={c*pow(3-(1<<t),-1,H)%H for t in range(1,h+1)}
        candidates.update(random.randrange(1,H,2) for _ in range(h))
        best=None
        for candidate in sorted(candidates):
            ww,add=advance(w,H,candidate);energy,gs=basis_energy(ww,H)
            key=(energy,max(ww),len(add),candidate)
            if best is None or key<best[0]:best=(key,candidate,ww,add,gs)
        _,c,w,add,gs=best;word+=add
        rows.append({'row':j+1,'coefficient':c,'passes':len(word),
                     'four_variance':best[0][0],'conductor':max(w)-H+1,'basis':gs})
    return {'h':h,'t':t,'preseed_levels':preseed_levels,'word':word,'apery':w,
            'rows':rows,'preseed_passes':base['preseed_passes'],'nominal_rows':base['nominal_rows']}


def main():
    results=[];checks=[];rng=Random(271035)
    for h in (6,8,10,12):
        for k in (0,min(h,h.bit_length())):
            selected=choose(h,k);base=construct(h,max(3,h.bit_length()),1,k)
            row={'h':h,'k':k,'rows':selected['rows'],'word':selected['word'],
                 'fixed_final':base['rows'][-1],'preseed_passes':selected['preseed_passes']}
            results.append(row)
            if h==6:checks.append({'h':h,'k':k,**verify(selected,rng)})
            print(json.dumps({'h':h,'k':k,'selected_final':selected['rows'][-1],
                              'fixed_four_variance':base['rows'][-1]['four_variance']}),flush=True)
    Path(__file__).with_name('scratch-root-oct27-precomputed-row-selection-lab.json').write_text(json.dumps({'results':results,'literal_checks':checks,'scope':'Pre-input arithmetic selection within the actual IGA price bound; no growing-size rate claim.'},indent=2),encoding='utf8')
    print(json.dumps({'literal_checks':checks}),flush=True)


if __name__=='__main__':main()
