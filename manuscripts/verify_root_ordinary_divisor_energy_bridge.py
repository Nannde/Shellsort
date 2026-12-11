from pathlib import Path
from itertools import permutations
from random import Random
from fractions import Fraction as F
import json
from scratch_root_ordinary_divisor_energy_bridge import (
    padded,pass_literal,cut_moments,rank_residue_charges,full_history,direct_sum_history)
from scratch_root_multiperiod_energy_transport import energy,project,real_step,atom_energies


def main():
    A={};rng=Random(499)
    def add(key,n=1):A[key]=A.get(key,0)+n
    for n in range(1,8):
        inputs=list(permutations(range(n))) if n<=6 else [tuple(rng.sample(range(n),n)) for _ in range(120)]
        for x in inputs:
            y=padded(x);M=len(y);v=tuple(r-i for i,r in enumerate(y))
            moments=cut_moments(x);assert energy(v)==2*sum(moments)
            d=1
            while d<=M:
                data=rank_residue_charges(y,d)
                assert data['projection_energy']==energy(project(v,d))
                d*=2;add('exact_joint_rank_residue_charge_identities')
            add('all_original_rank_cut_green_energy_identities')
            words=[(n+1,2,1,2,1),tuple(rng.randrange(1,2*M+1) for _ in range(8))+(1,)]
            for word in words:
                data=full_history(x,word,1)
                assert data['output']==tuple(range(n))
                assert data['periodic']['weighted_moves']<=data['periodic']['P0']
                add('arbitrary_N_same_original_full_atom_and_cost_histories')
                add('ordinary_padded_periodic_success_and_root_checks',len(word))
            # An independent ordinary direct-sum array with several copies,
            # arbitrary gaps crossing boundaries, and nondivisor periods.
            current=y;many=tuple(a+t*M for t in range(3) for a in y)
            word=words[1]
            for g in word:
                current,w,c,b=pass_literal(current,g)
                many,wm,cm,bm=pass_literal(many,g)
                assert many==tuple(a+t*M for t in range(3) for a in current)
                assert wm==3*w
                add('literal_rank_separated_block_complete_passes')
    for _ in range(120):
        n=rng.randrange(8,65);x=tuple(rng.sample(range(n),n));M=len(padded(x))
        word=tuple(rng.randrange(1,2*M) for _ in range(15))+(1,)
        data=full_history(x,word,2)
        assert data['output']==tuple(range(n))
        add('larger_all_N_joint_history_squared_weights')
    for n in range(1,5):
        for m in range(1,5):
            for x in permutations(range(n)):
                for y in permutations(range(m)):
                    word=(1,2,3,n+m,2,1)
                    data=direct_sum_history(x,y,word)
                    assert data['output']==tuple(range(n+m))
                    add('arbitrary_block_length_actual_stitching_comparison_boundaries',len(word))
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='deterministic arbitrary ordinary INPUT/word; exact moves bridge and paid comparisons/scans',
                distribution_warning='padded uniform INPUT is not uniform on the larger symmetric group')
    Path('scratch-root-ordinary-divisor-energy-bridge-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
