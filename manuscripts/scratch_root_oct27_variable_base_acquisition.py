"""Changing negative bases with a uniform paid OP envelope.

No input-dependent decisions. All actual passes have true 2/3 parents.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result


rk=module('rk_variable_base','scratch-agent-oct27-algebra-global-residue-minimized-kernel-probe.py')


def row_candidate(h,num,den,current,coefficient,t):
    assert 0<num<den and num*t>=den
    H=1<<h;p=(1<<t)-3;ell=(1<<t)+3
    c=coefficient*pow(-p,-1,H)%H;w=current[:];word=[];modules=[]
    for v in reversed(range(h)):
        cap=1<<(v+(num*(h-v)+den-1)//den)
        residue=c*(1<<v)%H;candidates=[]
        for depth in range(1,rk.ep.ternary_depth(ell)+1):
            after,extra,endpoint=rk.replacement(w,residue,H,depth)
            if endpoint//H<=cap:candidates.append((len(extra),endpoint,depth,after,extra))
        assert candidates,(h,num,den,t,v)
        _,endpoint,depth,w,extra=min(candidates,key=lambda z:z[:3])
        modules.append({'valuation':v,'endpoint':endpoint,'depth':depth,'passes':len(extra)})
        word+=extra
    return {'t':t,'p':p,'coefficient':c,'apery':w,'word':word,'modules':modules}


def construct(h,num=1,den=3,menu=None):
    H=1<<h;low=(den+num-1)//num
    if menu is None:menu=range(low,min(h,max(low,h.bit_length()+1))+1)
    menu=tuple(menu);assert menu and min(menu)>=low
    current=[r*(H+1) for r in range(H)];coefficient=1;product=1;word=[];rows=[]
    root_costs=[];root_price=0
    while product<H:
        candidates=[row_candidate(h,num,den,current,coefficient,t) for t in menu]
        # Exact rational benefit proxy: log2(p) lies between t-1 and t.
        # Choice is only a heuristic for the word, never a proof of its fee.
        chosen=min(candidates,key=lambda z:(F(len(z['word']),z['t']-1),len(z['word']),max(z['apery']),z['t']))
        current=chosen.pop('apery');coefficient=chosen['coefficient']
        product*=chosen['p'];word+=chosen['word']
        root=current[coefficient];root_costs.append(root)
        root_price+=(chosen['p']-1)*root
        cover=((H+product-1)//product-1)*(H+1)+root_price
        chosen['cumulative_passes']=len(word);chosen['product']=product
        chosen['root_cost']=root;chosen['cover']=cover
        chosen['conductor']=max(current)-H+1
        rows.append(chosen)
    # root0 has digit range one; j>=1 has p_j choices.
    cover=root_price
    assert max(current)<=cover
    bound=H*((1<<((num*h+den-1)//den))+1)*sum(r['p']-1 for r in rows)
    assert cover<=bound
    return {'h':h,'delta':[num,den],'menu':menu,'passes':len(word),
            'bases':[r['t'] for r in rows],'rows':rows,'word':word,
            'conductor':max(current)-H+1,'cover_conductor':max(0,cover-H+1),
            'uniform_cover_conductor':max(0,bound-H+1),
            'scope':'Actual input-independent matching word; no asymptotic fee improvement inferred.'}


def main():
    results=[]
    for h in (6,8,10,12,14):
        result=construct(h);results.append(result)
        print(json.dumps({k:v for k,v in result.items() if k not in ('rows','word')}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({'results':results},indent=2),encoding='utf8')


if __name__=='__main__':main()
