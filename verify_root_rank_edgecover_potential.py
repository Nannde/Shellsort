from itertools import permutations
from pathlib import Path
from random import Random
import json
from scratch_root_rank_edgecover_potential import exact_edgecover,potential,actual_history


def brute_cover(cost):
    M=len(cost);required=set(range(M-1));best=None
    edges=[(i,j) for i in range(M) for j in range(M) if i in required or j in required]
    for mask in range(1<<len(edges)):
        used=[edges[t] for t in range(len(edges)) if (mask>>t)&1]
        if not required.issubset({i for i,j in used}) or not required.issubset({j for i,j in used}):continue
        value=sum(cost[i][j] for i,j in used)
        if best is None or value<best:best=value
    return best


def main():
    rng=Random(502);A={};strict=[];savings=0
    def add(key,n=1):A[key]=A.get(key,0)+n
    for M in [2,3,4]:
        for _ in range(12 if M<4 else 6):
            costs=[[rng.randrange(0,20) for j in range(M)] for i in range(M)]
            result=exact_edgecover(costs)
            assert result['value']==brute_cover(costs)
            add('integer_reduction_vs_all_bipartite_edge_subsets')
    for n in range(2,9):
        inputs=list(permutations(range(n))) if n<=5 else [tuple(rng.sample(range(n),n)) for _ in range(30)]
        for x in inputs:
            data=potential(x)
            inv=sum(x[i]>x[j] for i in range(n) for j in range(i+1,n))
            assert data['value']>=2*inv
            if data['value']<data['assignment_value']:
                strict.append(dict(x=x,Phi=str(data['value']),assignment=str(data['assignment_value']),
                                   old=str(data['old_average_value']),edges=data['cover']['edges']))
            word=tuple(rng.randrange(1,n+2) for _ in range(5))+(1,)
            hist=actual_history(x,word)
            assert hist['output']==tuple(range(n)) and hist['final']==0
            savings+=sum(row['free_cover_reoptimization']>0 for row in hist['rows'])
            add('all_N_actual_cover_Bellman_and_reoptimization_passes',len(hist['rows']))
    assert not strict
    result=dict(status='passed',counts=A,strict_assignment_improvements=len(strict),
                strict_example=None,strict_free_reoptimizations=savings,lean_verified=False,
                scope='cover envelope equals diagonal/assignment by balance certificate; no strict cover improvement claim')
    Path('scratch-root-rank-edgecover-potential-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
