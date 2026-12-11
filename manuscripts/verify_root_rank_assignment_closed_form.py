from pathlib import Path
from itertools import permutations,combinations
from random import Random
from fractions import Fraction as F
import json
from scratch_root_rank_assignment_closed_form import potential,uniform_mean,indicator_potential,graph_green_value
from scratch_root_rank_assignment_potential import potential as assignment
from scratch_root_positive_rank_residue_kernel import reserve,weighted_kernel
from scratch_root_ordinary_divisor_energy_bridge import padded,pass_literal
from scratch_root_rank_edgecover_potential import potential as cover


def main():
    A={};rng=Random(5021)
    def add(key,n=1):A[key]=A.get(key,0)+n
    for M in [2,4,8,16]:
        for t in range(M+1):
            best=indicator_potential(range(t),M)
            subsets=combinations(range(M),t) if M<=8 else [rng.sample(range(M),t) for _ in range(10)]
            for sites in subsets:
                assert indicator_potential(sites,M)<=best
                add('balanced_interval_indicator_maximality')
    for n in range(2,9):
        inputs=list(permutations(range(n))) if n<=5 else [tuple(rng.sample(range(n),n)) for _ in range(30)]
        for x in inputs:
            data=potential(x);slow=assignment(x);cov=cover(x)
            M=data['period'];P=slow['kernel']
            assert data['value']==slow['value']==cov['value']==sum(P[i][i] for i in range(M))/M
            assert graph_green_value(x)==data['value']
            add('independent_absolute_rank_residue_Green_formula')
            add('fast_closed_form_vs_exact_assignment_and_cover')
            for i in range(M):
                for j in range(i+1,M):
                    assert 2*P[i][j]>=P[i][i]+P[j][j]
                    # Boundary basis i means threshold i+1, so the rank
                    # interval is [i+1,j+1), including original rank j.
                    y=padded(x);sites=[s for s,a in enumerate(y) if i+1<=a<j+1]
                    defect=indicator_potential(range(i+1,j+1),M)-indicator_potential(sites,M)
                    assert 2*P[i][j]-P[i][i]-P[j][j]==M*M*defect
                    add('exact_rank_interval_defect_and_diagonal_dual')
            old=data['value'];current=tuple(x)
            for g in tuple(rng.randrange(1,n+2) for _ in range(4))+(1,):
                current,W,C,B=pass_literal(current,g);new=potential(current)['value'];D=min(M,g&-g)
                assert old-new>=2*g*D*W
                old=new;add('fast_actual_complete_word_drift')
    for M in [2,4,8]:
        if M==8:
            # Eight-rank exact fast trace is cheap enough to enumerate all
            # original INPUTS; no larger uniform law is substituted.
            inputs=permutations(range(M))
        else:inputs=permutations(range(M))
        sums={1:F(0),2:F(0)};count=0
        for x in inputs:
            for alpha in [1,2]:sums[alpha]+=potential(x,alpha)['value']
            count+=1
        for alpha in [1,2]:
            assert sums[alpha]/count==uniform_mean(M,alpha)['Phi']
            add('all_original_INPUT_exact_mean_formulas')
    for n in [17,31,64,129,257,1024]:
        x=tuple(rng.sample(range(n),n));value=potential(x)['value']
        assert value>=2*sum(x[i]>x[j] for i in range(n) for j in range(i+1,n))
        add('large_all_N_fast_charge_evaluations')
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='exact diagonal optimizer, O(N log N) evaluation, interval defect, and original uniform mean',
                alpha1_mean_leading_ratio='7/8 of the old average potential, not a new sorting complexity order')
    Path('scratch-root-rank-assignment-closed-form-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
