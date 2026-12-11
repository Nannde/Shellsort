"""Strictly increasing, nonmultiple positive-parent acquisition candidates.

All discarded H multiples are genuinely retained. Resource cap returns
UNKNOWN, never a partial certificate. No input-key-dependent choices.
"""
from pathlib import Path
import json
from random import Random
from scratch_root_oct27_interleaved_geometric_acquisition import adjoin,basis_energy,verify


def compile_word(h,mode):
    H=1<<h;step=max(2,h.bit_length())
    targets=sorted(set(range(0,h,step))|{h-1},reverse=True)
    w=[r*(H+1) for r in range(H)];word=[];edges=[];calls=0
    cap=10000
    def acquire(g):
        nonlocal w,calls
        calls+=1
        if calls>cap:raise RuntimeError('resource cap')
        if g>=w[g%H]:return
        if mode in ('minimal','shift_minimal'):
            # Acquire a smaller READY representative, which really supplies g
            # by adding a nonnegative multiple of the retained H.
            r=g%H
            need=max(1,(w[2*r%H]+1)//2,(w[3*r%H]+2)//3)
            ready=r+max(0,(need-r+H-1)//H)*H
            if ready<=g:
                assert ready<w[r]
                word.append(ready);w=adjoin(w,ready,H)
                assert g>=w[g%H]
                return
        for k in (2,3):
            parent=k*g
            if parent>=w[parent%H]:continue
            candidates=[parent]
            shifted=parent-(k-1)*H
            if shifted>g:candidates.append(shifted)
            if mode in ('shift','shift_minimal'):selected=min(candidates)
            elif mode=='ready':
                ready=[a for a in candidates if 2*a>=w[2*a%H] and 3*a>=w[3*a%H]]
                selected=min(ready) if ready else max(candidates)
            else:selected=parent
            assert selected>g and parent>=selected and (parent-selected)%H==0
            acquire(selected);edges.append((g,parent,selected))
            assert parent>=w[parent%H]
        if g>=w[g%H]:return
        assert 2*g>=w[2*g%H] and 3*g>=w[3*g%H]
        word.append(g);w=adjoin(w,g,H)
    try:
        for v in targets:acquire(H+(1<<v))
    except (RuntimeError,RecursionError):
        return {'h':h,'mode':mode,'status':'UNKNOWN','calls':calls}
    energy,gs=basis_energy(w,H)
    return {'h':h,'mode':mode,'status':'complete','targets':targets,'calls':calls,
            'word':word,'apery':w,'parents':edges,'passes':len(word),'four_variance':energy,
            'basis':gs,'conductor':max(w)-H+1}


def main():
    rows=[];literal=[];rng=Random(271036)
    for h in (4,6,8,10,12):
        for mode in ('ordinary','ready','shift','minimal','shift_minimal'):
            r=compile_word(h,mode)
            rows.append({k:v for k,v in r.items() if k!='apery'})
            if h<=6 and r['status']=='complete':literal.append({'h':h,'mode':mode,**verify(r,rng)})
            print(json.dumps({k:v for k,v in r.items() if k not in ('word','apery','parents','basis')}),flush=True)
    Path(__file__).with_name('scratch-root-oct27-shifted-parent-compiler-lab.json').write_text(json.dumps({'rows':rows,'literal':literal,'scope':'Actual nonmultiple positive parent compiler; no asymptotic inference; capped cases are UNKNOWN.'},indent=2),encoding='utf8')
    print(json.dumps({'literal':literal}),flush=True)


if __name__=='__main__':main()
