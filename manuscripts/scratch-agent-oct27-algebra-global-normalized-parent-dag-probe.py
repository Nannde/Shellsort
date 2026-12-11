"""Actual normalized positive parents, distinct from fixed-shift compiler.

Missing kg is supplied by a larger-than-g real acquired distance a<=kg
of the same residue. All parent scans are counted; semigroup is exact.
"""
from pathlib import Path
import json
import importlib.util

spec=importlib.util.spec_from_file_location('kp','scratch-agent-oct27-algebra-global-op-dynamic-kernel-skip-probe.py')
kp=importlib.util.module_from_spec(spec);spec.loader.exec_module(kp)


def construct(h,step,policy):
    H=1<<h;old=[r*(H+1) for r in range(H)];word=[];calls=0
    targets=sorted(set(range(0,h,step))|{h-1},reverse=True)
    stack=set()
    def held(g):return g>=old[g%H]
    def acquire(g):
        nonlocal old,calls
        calls+=1
        if held(g):return
        assert g not in stack
        stack.add(g)
        for multiplier in (2,3):
            if held(multiplier*g):continue
            floor=(multiplier-1)*g
            if multiplier==2:floor=max(floor,g+1)
            residue=multiplier*g%H
            parent=residue+max(0,(floor-residue+H-1)//H)*H
            if policy=='fixed':parent=multiplier*g-(multiplier-1)*H
            assert g<parent<=multiplier*g
            assert (multiplier*g-parent)%H==0
            acquire(parent)
            assert held(multiplier*g)
        stack.remove(g)
        if held(g):return
        assert held(2*g) and held(3*g)
        word.append(g);old=kp.adjoin(old,g,H)
    for v in targets:acquire(H+(1<<v))
    energy=sum(min(old[r] for r in range(1,H) if r&-r==1<<v)**2-4**v for v in range(h))
    return {'h':h,'step':step,'policy':policy,'passes':len(word),
            'calls':calls,'conductor':max(old)-H+1,'four_basis_variance':energy,
            'word':word}


def main():
    results=[]
    for h in (4,6,8,10,12):
        for policy in ('normalized','fixed'):
            result=construct(h,max(2,h.bit_length()),policy);results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k!='word'}),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps({
        'scope':'finite exact legal normalized-parent DAG, full support paid; no asymptotic claim',
        'results':results},indent=2)+'\n',encoding='utf8')


if __name__=='__main__':main()
