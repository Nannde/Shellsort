"""Legal nonmultiple ternary kernels with exact positive-closure dominance."""
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('ep','scratch-agent-oct27-algebra-global-exact-odd-parent-budget-probe.py')
ep=importlib.util.module_from_spec(spec);spec.loader.exec_module(ep)


def minimum_ready(old,residue,H):
    threshold=max(1,ep.ceildiv(old[2*residue%H],2),ep.ceildiv(old[3*residue%H],3))
    return residue+max(0,ep.ceildiv(threshold-residue,H))*H


def replacement(old,residue,H,depth):
    current=old[:];word=[];endpoint=None
    for power in reversed(range(depth)):
        target_residue=3**power*residue%H
        gap=minimum_ready(current,target_residue,H)
        if gap<current[target_residue]:
            assert 2*gap>=current[2*gap%H] and 3*gap>=current[3*gap%H]
            word.append(gap);current=ep.kp.adjoin(current,gap,H)
        endpoint=gap
    return current,word,endpoint


def construct(h,t,cap_power=1,policy='cheapest'):
    H=1<<h;B=1<<t;p=B-3;ell=B+3
    J,power=0,1
    while power<H:J+=1;power*=p
    maxdepth=ep.ternary_depth(ell)
    envelope=[(1<<v)*(1<<ep.ceildiv(cap_power*(h-v),t)) for v in range(h)]
    current=[r*(H+1) for r in range(H)]
    c=1;inv=pow(-p,-1,H);word=[];rows=[];modules=[]
    for row in range(1,J+1):
        c=c*inv%H;start=len(word)
        for v in reversed(range(h)):
            residue=c*(1<<v)%H;candidates=[]
            for depth in range(1,maxdepth+1):
                following,extra,endpoint=replacement(current,residue,H,depth)
                if endpoint//H<=envelope[v]:
                    candidates.append((len(extra),endpoint,depth,following,extra))
            assert candidates,(h,t,cap_power,row,v)
            if policy=='cheapest':choice=min(candidates,key=lambda a:a[:3])
            elif policy=='smallest_endpoint':choice=min(candidates,key=lambda a:(a[1],a[0],a[2]))
            else:raise ValueError(policy)
            _,endpoint,depth,current,extra=choice
            modules.append({'row':row,'valuation':v,'gap':endpoint,'depth':depth,
                            'word_start':len(word),'word_end':len(word)+len(extra)})
            word+=extra
        rows.append({'row':row,'passes':len(word)-start})
    return {'h':h,'t':t,'cap_power':cap_power,'policy':policy,'rows':J,
            'passes':len(word),'conductor':max(current)-H+1,
            'row_stats':rows,'modules':modules,'word':word}


def main():
    results=[]
    for h,t,r in ((8,3,1),(10,3,1),(12,4,1),(14,4,1),(16,4,1),(16,5,1),(16,6,2)):
        for policy in ('cheapest','smallest_endpoint'):
            result=construct(h,t,r,policy);results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k not in ('word','row_stats','modules')}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'actual nonmultiple replacement kernels; uniform cap and positiveclosure proof; finite fees only',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
