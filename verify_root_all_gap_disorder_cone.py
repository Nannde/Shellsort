from pathlib import Path
from itertools import permutations,product
from fractions import Fraction as F
from random import Random
import json
from scratch_root_all_gap_disorder_cone import (
    inventory,energy_fast,uniform_mean,dyadic_weights,potential,actual_priced_history)
from scratch_root_ordinary_divisor_energy_bridge import pass_literal
from scratch_root_rank_assignment_closed_form import potential as closed_phi,square_charge_sum
from scratch_root_positive_rank_residue_kernel import reserve


def binary_sort(b,g):
    x=list(b)
    for r in range(min(g,len(b))):x[r::g]=sorted(x[r::g])
    return tuple(x)


def binary_inversions(b,d):
    return sum(b[i]>b[j] for i in range(len(b)) for j in range(i+d,len(b),d))


def main():
    A={};rng=Random(503)
    def add(key,n=1):A[key]=A.get(key,0)+n
    for n in range(2,8):
        inputs=permutations(range(n)) if n<=6 else [tuple(rng.sample(range(n),n)) for _ in range(120)]
        sums={d:F(0) for d in range(1,n+2)};count=0
        for x in inputs:
            for d in range(1,n+2):
                old=inventory(x,d);assert old['energy']==energy_fast(x,d)
                sums[d]+=old['energy'];add('exact_ordinary_complete_pass_energy_disorders')
                for g in range(1,n):
                    y=pass_literal(x,g)[0];new=inventory(y,d)
                    assert all(a>=b for a,b in zip(old['crossings'],new['crossings']))
                    assert old['energy']>=new['energy']
                    if g%d==0:
                        actual=inventory(x,g)
                        assert old['energy']-new['energy']==2*g*actual['span']
                        for a,b,c in zip(old['crossings'],new['crossings'],actual['crossings']):
                            assert d*(a-b)==g*c
                        add('exact_binary_divisor_scale_conservation')
                    add('all_gap_threshold_inventory_monotonicity')
            assert potential(x,dyadic_weights(n))==closed_phi(x)['value']
            add('old_rank_Green_potential_period_free_identification')
            count+=1
        if n<=6:
            for d in sums:
                assert sums[d]/count==uniform_mean(n,d)
                add('exact_all_original_INPUT_mean_disorders')
    for n in range(2,10):
        for b in product([0,1],repeat=n):
            for g in range(1,n):
                out=binary_sort(b,g)
                for d in range(1,n):
                    assert binary_inversions(out,d)<=binary_inversions(b,d)
                    add('independent_exhaustive_binary_complete_sorts')
    # Direct registered rank-kernel identity on equal-length classes.
    for M in [4,6,8,9,10,12]:
        for _ in range(8):
            x=tuple(rng.sample(range(M),M))
            for d in range(1,M+1):
                if M%d:continue
                K=reserve(x,d);I=inventory(x,d)
                assert all(K[t-1][t-1]==2*M*d*I['crossings'][t] for t in range(1,M+1))
                add('rank_residue_diagonal_equals_actual_binary_inventory')
    for n in range(3,33):
        for _ in range(4):
            x=tuple(rng.sample(range(n),n));word=tuple(rng.randrange(1,n+2) for _ in range(10))+(1,)
            prices=[{d:F(rng.randrange(0,8),rng.randrange(1,5))
                     for d in rng.sample(range(1,n+1),min(n,5))} for _ in range(len(word)+1)]
            hist=actual_priced_history(x,word,prices)
            assert hist['output']==tuple(range(n))
            add('complete_same_INPUT_paid_repricing_histories')
    x=(1,3,2,4,5,0);g=3;d=2;y=pass_literal(x,g)[0]
    old=inventory(x,d);new=inventory(y,d)
    assert old['inversions']==2 and new['inversions']==3
    assert old['span']==7 and new['span']==4
    add('unweighted_moves_inventory_is_not_the_monotone_quantity')
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='period-free all-N/all-gap binary inventories, Green identity, divisor conservation, paid time weights',
                interpretation='span weights essential; no matching asymptotic complexity claimed')
    Path('scratch-root-all-gap-disorder-cone-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
