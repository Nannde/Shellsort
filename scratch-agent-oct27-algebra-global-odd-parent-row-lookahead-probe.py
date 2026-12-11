"""Paid exact-parent lookahead over an entire coefficient row.

At a row boundary, compare all-cheap-feasible and frontloaded stronger
parent policies by actually building their positive semigroups. Select
before reading input. No old macro endpoint identity is asserted.
"""
import importlib.util
from math import log2
from pathlib import Path
import json

spec=importlib.util.spec_from_file_location('ep','scratch-agent-oct27-algebra-global-exact-odd-parent-budget-probe.py')
ep=importlib.util.module_from_spec(spec);spec.loader.exec_module(ep)


def build_row(distances,h,t,cap_power,coefficient,strong_depth):
    H=1<<h;ell=(1<<t)+3
    envelope=[(1<<v)*(1<<ep.ceildiv(cap_power*(h-v),t)) for v in range(h)]
    old=distances[:];word=[];chosen=[]
    for v in reversed(range(h)):
        residue=coefficient*(1<<v)%H;candidates=[]
        for L in range(3,ell+1,2):
            threshold=max(1,ep.ceildiv(old[2*residue%H],2),ep.ceildiv(old[L*residue%H],L))
            gap=residue+max(0,ep.ceildiv(threshold-residue,H))*H
            if gap//H>envelope[v]:continue
            candidates.append((ep.ternary_depth(L),gap,L))
        assert candidates
        min_depth=min(c[0] for c in candidates)
        permitted=[c for c in candidates if c[0]<=max(min_depth,strong_depth)]
        if strong_depth:
            depth,gap,L=min(permitted,key=lambda c:(c[1],c[0],c[2]))
        else:depth,gap,L=min(permitted)
        chosen.append((v,L,gap))
        for b in reversed(range(depth)):
            helper=3**b*gap
            if helper>=old[helper%H]:continue
            assert 2*helper>=old[2*helper%H] and 3*helper>=old[3*helper%H]
            word.append(helper);old=ep.kp.adjoin(old,helper,H)
    return old,word,chosen


def construct(h,t,cap_power,horizon=2):
    H=1<<h;ell=(1<<t)+3;p=(1<<t)-3
    J,power=0,1
    while power<H:J+=1;power*=p
    max_depth=ep.ternary_depth(ell);inv=pow(-p,-1,H)
    coefficients=[pow(inv,j,H) for j in range(J+1)]
    state=[r*(H+1) for r in range(H)];word=[];history=[]
    for row in range(1,J+1):
        candidates=[]
        for depth in range(max_depth+1):
            following,addition,chosen=build_row(state,h,t,cap_power,coefficients[row],depth)
            fee=len(addition)
            tail=following
            for future in range(row+1,min(J,row+horizon-1)+1):
                tail,extra,_=build_row(tail,h,t,cap_power,coefficients[future],0)
                fee+=len(extra)
            candidates.append((fee,len(addition),max(following),depth,following,addition,chosen))
        _,_,_,depth,state,addition,chosen=min(candidates,key=lambda c:c[:4])
        word+=addition
        history.append({'row':row,'chosen_strong_depth':depth,'passes':len(addition),
                        'multipliers':[L for _,L,_ in chosen]})
    return {'h':h,'t':t,'cap_power':cap_power,'horizon':horizon,
            'passes':len(word),'conductor':max(state)-H+1,'rows':history,'word':word}


def main():
    results=[]
    for h,t,r in ((10,3,1),(12,4,1),(14,4,1),(12,6,2),(14,6,2)):
        for horizon in (2,3):
            result=construct(h,t,r,horizon);results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k not in ('word','rows')})+
                  ' choices='+str([row['chosen_strong_depth'] for row in result['rows']]),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'fixed-arithmetic paid row lookahead, uniformoutputcap; finite candidates only',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
