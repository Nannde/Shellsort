"""Actual S-order predecessor replacement of a complete ready kernel."""
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('ep','scratch-agent-oct27-algebra-global-exact-odd-parent-budget-probe.py')
ep=importlib.util.module_from_spec(spec);spec.loader.exec_module(ep)


def all_ready(old,H):
    values=[]
    for residue in range(H):
        threshold=max(1,ep.ceildiv(old[2*residue%H],2),ep.ceildiv(old[3*residue%H],3))
        gap=residue+max(0,ep.ceildiv(threshold-residue,H))*H
        values.append(gap)
    return values


def replace_kernel(old,g,H,depth,policy):
    state=old[:];word=[]
    for power in reversed(range(depth)):
        requested=3**power*g
        if requested>=state[requested%H]:continue
        candidates=[]
        for gap in all_ready(state,H):
            if gap>=state[gap%H]:continue
            difference=requested-gap
            if difference<0 or difference<state[difference%H]:continue
            if policy=='smallest':score=(gap,)
            elif policy=='genus':
                updated=[min(state[r],gap+state[(r-gap)%H]) for r in range(H)]
                saving=sum(a-b for a,b in zip(state,updated))
                score=(-saving,gap)
            else:raise ValueError(policy)
            candidates.append((score,gap))
        assert candidates
        gap=min(candidates)[1]
        assert 2*gap>=state[2*gap%H] and 3*gap>=state[3*gap%H]
        word.append(gap);state=ep.kp.adjoin(state,gap,H)
        assert requested>=state[requested%H]
    assert g>=state[g%H]
    return state,word,state[g%H]


def construct(h,t,cap_power,policy):
    H=1<<h;p=(1<<t)-3;ell=(1<<t)+3
    J,power=0,1
    while power<H:J+=1;power*=p
    depthmax=ep.ternary_depth(ell)
    cap=[(1<<v)*(1<<ep.ceildiv(cap_power*(h-v),t)) for v in range(h)]
    state=[r*(H+1) for r in range(H)]
    c=1;inv=pow(-p,-1,H);word=[];rows=[]
    for row in range(1,J+1):
        c=c*inv%H;start=len(word)
        for v in reversed(range(h)):
            residue=c*(1<<v)%H;candidates=[]
            for depth in range(1,depthmax+1):
                L=3**depth
                threshold=max(1,ep.ceildiv(state[2*residue%H],2),ep.ceildiv(state[L*residue%H],L))
                g=residue+max(0,ep.ceildiv(threshold-residue,H))*H
                if g//H>cap[v]:continue
                following,extra,endpoint=replace_kernel(state,g,H,depth,policy)
                candidates.append((len(extra),endpoint,depth,following,extra))
            assert candidates
            _,_,_,state,extra=min(candidates,key=lambda a:a[:3]);word+=extra
        rows.append({'row':row,'passes':len(word)-start})
    return {'h':h,'t':t,'cap_power':cap_power,'policy':policy,'passes':len(word),
            'conductor':max(state)-H+1,'rows':rows,'word':word}


def main():
    results=[]
    for h,t,r in ((5,3,1),(6,3,1),(8,3,1),(10,3,1)):
        for policy in ('smallest','genus'):
            result=construct(h,t,r,policy);results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k not in ('word','rows')}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'actual true S-predecessor ready replacement, full fee paid; uniform cap and output fallback',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
