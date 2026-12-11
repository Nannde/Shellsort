from pathlib import Path
from itertools import permutations
from random import Random
from fractions import Fraction as F
import json
from scratch_root_rank_excess_hinge_ledger import (
    lag_hinge,chain_hinge,fee,harmonic_table,actual_history,concave_curvatures,uniform_hinge_mean)
from scratch_root_ordinary_divisor_energy_bridge import pass_literal


def main():
    A={};rng=Random(504)
    def add(key,n=1):A[key]=A.get(key,0)+n
    for n in range(2,8):
        inputs=permutations(range(n)) if n<=6 else [tuple(rng.sample(range(n),n)) for _ in range(150)]
        mean_sums={(d,r):F(0) for d in range(1,n) for r in range(n)};number=0
        for x in inputs:
            initial={(lag,r):lag_hinge(x,lag,r) for lag in range(1,n) for r in range(n)}
            for d,r in mean_sums:mean_sums[d,r]+=sum(initial[lag,r] for lag in range(d,n,d))
            number+=1
            for g in range(1,n):
                y=pass_literal(x,g)[0]
                for (lag,r),value in initial.items():
                    assert lag_hinge(y,lag,r)<=value
                    add('exact_lag_hinges_all_ordinary_passes')
        if n<=6:
            for (d,r),total in mean_sums.items():
                assert total/number==uniform_hinge_mean(n,d,r)
                add('all_original_INPUT_exact_hinge_budget_means')
    for n in range(2,13):
        for _ in range(8):
            x=tuple(rng.sample(range(n),n));word=tuple(rng.randrange(1,n+2) for _ in range(9))+(1,)
            harmonic=harmonic_table(n);raw=(F(0),)+tuple(F(1) for _ in range(n-1))
            for phi in [harmonic,raw]:
                result=actual_history(x,word,phi)
                assert result['output']==tuple(range(n))
                assert all(row['W']==row['gross_rank_span']-row['excess_rebate'] for row in result['rows'])
                assert all(value<=result['rank_tail_foreign_budget'][key]
                           for key,value in result['rank_tail_production'].items())
                add('all_rank_span_tail_full_history_foreign_regeneration',len(result['rank_tail_production']))
                add('actual_complete_concave_fee_regeneration_histories')
                add('exact_successful_shift_rankspan_rebate_passes',len(result['rows']))
    for _ in range(5000):
        a,b=sorted([rng.randrange(-10,20) for i in range(2)])
        c,d=sorted([rng.randrange(-10,20) for i in range(2)]);r=rng.randrange(0,20)
        hinge=lambda x,y:max(0,x-y-r)
        gap=hinge(a,d)+hinge(b,c)-hinge(a,c)-hinge(b,d)
        overlap=max(0,min(b,d+r)-max(a,c+r))
        assert gap==overlap>=0
        add('independent_shifted_hinge_Monge_overlap_identities')
    # The old concave-monotone hope is FALSE, but its exact growth is paid
    # by the foreign higher-span hinge clocks proved in this note.
    x=(2,0,3,4,5,1);y=pass_literal(x,3)[0];phi=harmonic_table(6)
    assert fee(x,2,phi)==F(11,6) and fee(y,2,phi)==2
    hist=actual_history(x,(3,2,1),phi)
    assert hist['production'][2]>=F(1,6)
    assert hist['production'][2]<=hist['foreign_hinge_budget'][2]
    add('genuine_harmonic_regeneration_paid_on_same_input')
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='exact-lag convex rank hinges; unweighted/harmonic regeneration and actual excess rebate',
                boundary='concave costs are paid with real foreign hinge loss, not assumed monotone')
    Path('scratch-root-rank-excess-hinge-ledger-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
