"""Fresh checks for PR certificates and their complete integer compilation."""
from fractions import Fraction as F
import json
from scratch_root_oct26_circular_code_certificate import build,check
from scratch_root_oct26_code_price_regularization import regularize
from scratch_root_oct26_chronological_grid_rounding import compile_code
from scratch_root_oct26_staircase_compiler import Staircase
from verify_root_oct26_staircase_compiler import dijkstra
from scratch_root_oct26_joint_binary_history import source,insertion


def main():
    rows=json.load(open('scratch-root-oct26-resource-only-32-lab.json',encoding='utf-8'))['history']
    cases=[]
    passes=moves=comparisons=0
    for t in (3,6,12,30,32):
        original=build(rows[:t])
        changed,info=regularize(original)
        check(changed)
        for q in (17,64,257):
            compiled=compile_code(changed,q)
            state=Staircase(q)
            for g in compiled['word']:
                state=state.acquire(g)
            independent=dijkstra(q,[q,q+1]+compiled['word'])
            assert independent==[state.apery(r) for r in range(q)]
            n=3*q*q+1
            if q<=64:
                a=source(n,q)
                for g in compiled['word']:
                    for k in (2*g,3*g):
                        assert all(a[i]<a[i+k] for i in range(max(0,n-k)))
                    w,c=insertion(a,g)
                    assert w<=n//2 and 0<=c-w<=max(0,n-g)
                    passes+=1
                    moves+=w
                    comparisons+=c
            cases.append(dict(t=t,q=q,L=info['L'],passes=compiled['passes'],
                              conductor=compiled['conductor'],bound=compiled['bound']))
    out=dict(cases=cases,literal_passes=passes,moves=moves,comparisons=comparisons,
             scope='PR/DR finite certificate and actual history checks; no new asymptotic bound')
    with open('scratch-root-oct26-code-price-regularization-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps({k:v for k,v in out.items() if k!='cases'}|{'cases':len(cases)}))


if __name__=='__main__':
    main()
