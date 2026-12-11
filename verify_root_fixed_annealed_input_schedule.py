from pathlib import Path
from fractions import Fraction
from itertools import permutations,product
from random import Random
from collections import Counter
from math import isqrt
import json
from scratch_root_fixed_annealed_input_schedule import (
    BASE_CAP,arity,cap_path,merger_certificate,global_certificate,literal,
    fix_count,fix_inputs,exact_fix_means,bounded_joint_selector,
    canonical_merger_bounded)
from scratch_root_periodic_odd_gap_annealing import sampled_word
from scratch_root_full_rank_cycle_transport import cap_recursive_word


def main():
    A={};rng=Random(496)
    def add(key,n=1):A[key]=A.get(key,0)+n
    # Huge integers, tiny proof certificates: no residue vector enumeration.
    for b in [256,257,288,512,1024]:
        for offset in [1,73]:
            n=(1<<b)+offset
            data=merger_certificate(n)
            assert data['status']=='PROVED_FIXED_WORD_MEAN_UPPER'
            assert data['k']==arity(n)
            assert data['passes']<=133*(b+1)
            assert data['total_per_size_upper']<=66400*(b+1)
            for row in data['size_pair']:
                assert row['size']>=8*row['H']
                assert row['tail_upper']+row['rare_upper']<=row['size']
            add('large_integer_full_rank_mean_certificates')
    assert canonical_merger_bounded(BASE_CAP+1)['status']=='UNKNOWN'
    add('exact_synthesis_budget_honesty')
    # All b values: exact staircase and the at-most-three-visits square bins.
    for initial in range(1,10001):
        b=initial;visits=Counter();weight=0
        while b>=256:
            s=isqrt(b);visits[s]+=1;weight+=b+1;b-=s
        assert max(visits.values(),default=0)<=3
        assert weight<=(isqrt(initial)+2)**3
        add('exact_log_cap_staircase_telescoping')
    for _ in range(120):
        b=rng.randrange(256,2049);n=(1<<b)+rng.getrandbits(b)
        path=cap_path(n)
        weight=sum(row['b']+1 for row in path['rows'])
        assert weight<=(isqrt(b)+2)**3
        for row in path['rows']:
            assert row['child']-1==(row['cap']-1)//row['k']
        assert path['base']<=BASE_CAP
        assert global_certificate(n)['passes_upper']>=1+133*weight
        add('actual_all_N_cap_paths')
    # Independent original-permutation factorial fibers after completed children.
    # These are true INPUT counts, not an assumed uniform image law.
    for N in range(3,9):
        for k in range(2,min(N,5)):
            pushed=Counter()
            for x in permutations(range(N)):
                y=list(x)
                for r in range(k):y[r::k]=sorted(y[r::k])
                pushed[tuple(y)]+=1
            assert set(pushed)==set(fix_inputs(N,k))
            assert len(pushed)==fix_count(N,k)
            assert len(set(pushed.values()))==1
            add('true_original_uniform_completed_child_pushforwards')
    # Exact joint minimization and a second brute-force original INPUT mean.
    for cap in range(4,9):
        for k in range(2,min(cap,5)):
            # Finite calibration supports, explicitly not the huge asymptotic
            # annealing support. All words are fixed before the input.
            candidates=sorted(set((g,h,1) for g in range(1,cap)
                                  for h in [1,cap//2]))
            selected=bounded_joint_selector(cap,k,candidates)
            assert selected['status']=='EXACT_FINITE_SELECTION'
            assert selected['objective']<=selected['candidate_mean_objective']
            all_objectives=[]
            for word in candidates:
                pair=[]
                for m in [cap,cap-1]:
                    total=count=0
                    for x in permutations(range(m)):
                        y=list(x)
                        for r in range(k):y[r::k]=sorted(y[r::k])
                        total+=literal(y,word)[1];count+=1
                    pair.append(Fraction(total,count*m))
                all_objectives.append((sum(pair),word))
            assert (selected['objective'],selected['word'])==min(all_objectives)
            add('joint_exact_selector_independent_original_mean_crosschecks')
    # Same word for two actual sizes at every cap: arbitrary-N composition.
    # Fixed seeded words calibrate stitching only, not the mean theorem.
    def builder(n,k):return sampled_word(n,k,n+496*k)['word']
    def smallarity(n):return min(n-1,max(2,arity(n)))
    for n in range(3,101):
        word=cap_recursive_word(n,builder,smallarity,base_cap=2)
        assert all(1<=g<n for g in word)
        for m in [n,n-1]:
            for _ in range(10):
                x=list(range(m));rng.shuffle(x)
                assert literal(x,word)[0]==tuple(range(m))
                add('same_word_two_sizes_full_actual_histories')
    # General finite selection arithmetic and full TOTAL accounting.
    for _ in range(2000):
        L=rng.randrange(1,10000);P=rng.randrange(1,1000);D=128*L+4*P+1
        assert 4*D+2*(L+P)==514*L+18*P+4
        add('paid_total_coefficients')
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='exact certificates/stitching/selection; all-size rate proved analytically',
                rate='uniform ORIGINAL INPUT fixed-word expected W+C+scans O(N log^(3/2) N)',
                synthesis='finite exact offline selection; no efficient synthesis claim')
    Path('scratch-root-fixed-annealed-input-schedule-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
