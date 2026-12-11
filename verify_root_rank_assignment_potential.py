from itertools import permutations
from pathlib import Path
from random import Random
from fractions import Fraction as F
import json
from scratch_root_rank_assignment_potential import hungarian,potential,actual_history


def main():
    rng=Random(501);A={};strict=[];reopt=0;scales=[]
    def add(key,n=1):A[key]=A.get(key,0)+n
    for n in range(1,8):
        for _ in range(25):
            costs=[[rng.randrange(-20,80) for j in range(n)] for i in range(n)]
            result=hungarian(costs)
            brute=min(sum(costs[i][pi[i]] for i in range(n)) for pi in permutations(range(n)))
            assert result['value']==brute
            add('exact_assignment_primal_dual_vs_all_permutations')
    for n in range(2,9):
        inputs=list(permutations(range(n))) if n<=5 else [tuple(rng.sample(range(n),n)) for _ in range(30)]
        for x in inputs:
            data=potential(x,alpha=1)
            assert data['value']<=data['old_average_potential']
            inv=sum(x[i]>x[j] for i in range(n) for j in range(i+1,n))
            assert data['value']>=2*inv
            if data['value']<data['old_average_potential']:
                strict.append(dict(x=x,assignment=data['assignment'],Phi=str(data['value']),
                                   old=str(data['old_average_potential'])))
            word=tuple(rng.randrange(1,n+2) for _ in range(5))+(1,)
            hist=actual_history(x,word)
            assert hist['output']==tuple(range(n)) and hist['final']==0
            reopt+=sum(row['free_reoptimization_saving']>0 for row in hist['rows'])
            add('ordinary_full_history_exact_Bellman_inequalities',len(hist['rows']))
    for n in [4,8,16,32]:
        x=tuple(reversed(range(n)))
        for alpha in [1,2]:
            data=potential(x,alpha)
            scales.append(dict(n=n,alpha=alpha,Phi=str(data['value']),
                               old=str(data['old_average_potential']),assignment=data['assignment']))
            add('exact_reverse_scale_calibrations')
    assert strict
    assert potential(tuple(range(129)),max_period=128)['status']=='UNKNOWN'
    result=dict(status='passed',counts=A,strict_improvement_inputs=len(strict),
                strict_improvement_example=strict[0],free_reoptimization_savings=reopt,
                reverse_scale_calibrations=scales,lean_verified=False,
                scope='proved all-N actual-orbit assignment potential; no asymptotic matching extrapolation')
    Path('scratch-root-rank-assignment-potential-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
