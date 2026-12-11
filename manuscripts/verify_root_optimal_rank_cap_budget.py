from pathlib import Path
from random import Random
from fractions import Fraction as F
from itertools import permutations
import json
from scratch_root_optimal_rank_cap_budget import cap_table,cap_mixture,bound,optimal_bound
from scratch_root_rank_excess_hinge_ledger import harmonic_table
from scratch_root_live_gap_clock_cover import defect_clocks


def main():
    rng=Random(506);A={};harmonic_better=[];raw_better=[];interior=[]
    def add(key,n=1):A[key]=A.get(key,0)+n
    for n in range(2,20):
        for _ in range(30):
            mass=[rng.randrange(0,12) for _ in range(n-1)]
            if not sum(mass):mass[0]=1
            weights={k:F(mass[k-1],sum(mass)) for k in range(1,n)}
            phi=tuple(sum((weights[k]*min(delta,k) for k in weights),F(0)) for delta in range(n))
            assert cap_mixture(phi)==weights
            add('exact_normalized_concave_cap_decompositions')
    for n in range(3,11):
        source=list(permutations(range(n))) if n<=4 else [tuple(rng.sample(range(n),n)) for _ in range(40)]
        for x in source:
            prefix=rng.sample(range(2,n),rng.randrange(1,n-1));word=tuple(prefix)+(1,)
            data=optimal_bound(x,word);H=harmonic_table(n);mix=cap_mixture(H)
            exact_harmonic=bound(x,word,H)
            averaged=sum((mix[row['cap']]*row['value'] for row in data['rows']),F(0))
            assert exact_harmonic['value']==averaged>=data['value']>=data['moves']
            raw=data['rows'][0]['value'];linear=data['rows'][-1]['value']
            assert data['value']<=min(raw,linear)
            if data['value']<exact_harmonic['value']:
                harmonic_better.append(dict(n=n,x=x,word=word,k=data['cap'],opt=str(data['value']),
                                             harmonic=str(exact_harmonic['value']),raw=str(raw),linear=str(linear)))
            if data['value']<raw:
                raw_better.append(dict(n=n,x=x,word=word,k=data['cap'],opt=str(data['value']),
                                      raw=str(raw),harmonic=str(exact_harmonic['value']),linear=str(linear)))
            if 1<data['cap']<n-1:interior.append(dict(n=n,x=x,word=word,k=data['cap'],opt=str(data['value']),raw=str(raw)))
            for row in data['rows']:
                k=row['cap'];clock=defect_clocks(x,cap_table(n,k))
                assert all(clock[ell]==sum(max(0,x[i]-x[i+ell]-k) for i in range(n-ell)) for ell in range(1,n))
                add('single_rank_hinge_cap_clock_identities')
            add('complete_same_input_cap_extreme_optimum_histories')
    assert harmonic_better
    assert optimal_bound(tuple(range(65)),(1,),max_size=64)['status']=='UNKNOWN'
    result=dict(status='passed',counts=A,strict_harmonic_improvements=len(harmonic_better),
                strict_example=harmonic_better[0],strict_raw_improvements=len(raw_better),
                interior_optima=len(interior),interior_example=interior[0] if interior else None,lean_verified=False,
                scope='sharp optimization of the full 505 concave-fee budget; no input-adaptive gap choice')
    Path('scratch-root-optimal-rank-cap-budget-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
