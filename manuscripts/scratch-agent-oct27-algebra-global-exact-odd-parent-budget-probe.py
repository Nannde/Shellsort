"""Uniform-output changing-endpoint OP family with exact positive parents.

All kernel helpers are executed or omitted only as actually semigroup-held.
No first near-H table; original endpoint identity is not assumed.
"""
import importlib.util
from pathlib import Path
import json

spec=importlib.util.spec_from_file_location('kp','scratch-agent-oct27-algebra-global-op-dynamic-kernel-skip-probe.py')
kp=importlib.util.module_from_spec(spec);spec.loader.exec_module(kp)


def ceildiv(a,b):return (a+b-1)//b


def ternary_depth(multiplier):
    result,power=0,1
    while power<multiplier:result+=1;power*=3
    return result


def construct(h,t,policy='smallest_depth',cap_power=1,parent_family='allodd'):
    H=1<<h;B=1<<t;p=B-3;ell=B+3
    J,power=0,1
    while power<H:J+=1;power*=p
    assert 1<=cap_power<=t
    envelope=[(1<<v)*(1<<ceildiv(cap_power*(h-v),t)) for v in range(h)]
    distances=[r*(H+1) for r in range(H)]
    coefficient=1;inv=pow(-p,-1,H)
    word=[];rows=[];multipliers={};macrodepth=0;modules=[]
    for row in range(1,J+1):
        coefficient=coefficient*inv%H
        start=len(word);rowdepth=0;chosen=[]
        for v in reversed(range(h)):
            residue=coefficient*(1<<v)%H
            candidates=[]
            parent_choices=(range(3,ell+1,2) if parent_family=='allodd'
                            else [3**a for a in range(1,ternary_depth(ell)+1)])
            for L in parent_choices:
                threshold=max(1,ceildiv(distances[2*residue%H],2),
                              ceildiv(distances[L*residue%H],L))
                gap=residue+max(0,ceildiv(threshold-residue,H))*H
                if gap//H>envelope[v]:continue
                depth=ternary_depth(L)
                candidates.append((depth,gap,L))
            assert candidates, (h,t,row,v)
            if policy=='smallest_depth':
                depth,gap,L=min(candidates)
            elif policy=='smallest_gap':
                depth,gap,L=min(candidates,key=lambda c:(c[1],c[0],c[2]))
            else:raise ValueError(policy)
            assert gap//H<=envelope[v]
            assert 2*gap>=distances[2*gap%H] and L*gap>=distances[L*gap%H]
            chosen.append(L);rowdepth+=depth
            multipliers[L]=multipliers.get(L,0)+1
            module_start=len(word)
            for b in reversed(range(depth)):
                helper=3**b*gap
                if helper>=distances[helper%H]:continue
                assert 2*helper>=distances[2*helper%H]
                assert 3*helper>=distances[3*helper%H]
                word.append(helper)
                distances=kp.adjoin(distances,helper,H)
            assert gap>=distances[gap%H]
            modules.append({'row':row,'valuation':v,'gap':gap,'odd_parent':L,
                            'depth':depth,'word_start':module_start,'word_end':len(word)})
        macrodepth+=rowdepth
        rows.append({'row':row,'passes':len(word)-start,'kernel_depth_sum':rowdepth,
                     'multipliers':chosen})
    return {'h':h,'t':t,'cap_power':cap_power,'parent_family':parent_family,
            'policy':policy,'rows':J,'actual_passes':len(word),
            'unpruned_kernel_depth_sum':macrodepth,'multiplier_counts':multipliers,
            'conductor':max(distances)-H+1,'row_stats':rows,'word':word,'modules':modules}


def main():
    results=[]
    for h,t in ((8,3),(10,3),(12,4),(14,4),(16,4),(16,5)):
        for policy in ('smallest_depth','smallest_gap'):
            result=construct(h,t,policy);results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k not in ('word','row_stats','modules')}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'actual positive-parent kernels; uniform OP envelope preserved; no asymptotic improvement claim',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
