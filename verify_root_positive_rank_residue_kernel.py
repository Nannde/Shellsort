from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
from random import Random
import json
from scratch_root_positive_rank_residue_kernel import (
    rank_fields,gram_tail,reserve,reserve_from_joint_charges,rank_crossings,
    weighted_kernel,actual_rank_pair_history)
from scratch_root_ordinary_divisor_energy_bridge import pass_literal,padded
from scratch_root_multiperiod_energy_transport import real_step,energy,project


def binary_pass(a,g):
    a=list(a);W=0
    for i in range(g,len(a)):
        v=a[i];j=i
        while j>=g and a[j-g]>v:a[j]=a[j-g];j-=g;W+=1
        a[j]=v
    return tuple(a),W


def main():
    rng=Random(500);A={}
    def add(key,n=1):A[key]=A.get(key,0)+n
    for M in [2,3,4,5,6]:
        inputs=list(permutations(range(M))) if M<=5 else [tuple(rng.sample(range(M),M)) for _ in range(100)]
        for x in inputs:
            fields=rank_fields(x)
            assert all(F(sum(v[i] for v in fields),M)==x[i]-i for i in range(M))
            for d in range(1,M+1):
                if M%d:continue
                K=reserve(x,d)
                assert K==reserve_from_joint_charges(x,d)
                v=tuple(x[i]-i for i in range(M))
                assert sum(map(sum,K),F(0))/M**2==energy(v)-energy(project(v,d))
                add('exact_positive_rank_pair_reserves_and_scalar_recovery')
            for g in range(1,M+1):
                y=pass_literal(x,g)[0];I=rank_crossings(x,g)
                for tau in range(1,M+1):
                    binary=tuple(int(a>=tau) for a in x)
                    bout,W=binary_pass(binary,g)
                    assert W==I[tau-1]
                    assert bout==tuple(int(a>=tau) for a in y)
                    assert real_step(fields[tau-1],g)==rank_fields(y)[tau-1]
                    add('same_input_binary_actual_orbit_and_monotone_coarsening')
                for d in range(1,M+1):
                    if M%d:continue
                    old=reserve(x,d);new=reserve(y,d)
                    assert all(old[i][j]>=new[i][j] for i in range(M) for j in range(M))
                    add('complete_pass_entrywise_rank_pair_tail_dissipation',M*M)
    for n in range(2,17):
        samples=8 if n<=8 else 3
        for _ in range(samples):
            x=padded(tuple(rng.sample(range(n),n)));M=len(x)
            word=tuple(rng.randrange(1,M+2) for _ in range(7))+(1,)
            data=actual_rank_pair_history(x,word,alpha=1)
            assert data['output']==tuple(range(M))
            assert all(a==0 for row in data['final_kernel'] for a in row)
            add('full_history_positive_rank_pair_weighted_occupation',M*M)
    # Exact Monge identity for two arbitrary monotone tables, independently
    # of the binary rank-basis implementation.
    for _ in range(3000):
        a,b=sorted([rng.randrange(0,12) for _ in range(2)])
        c,d=sorted([rng.randrange(0,12) for _ in range(2)])
        f=[];h=[];u=v=0
        for i in range(12):u+=rng.randrange(0,5);v+=rng.randrange(0,5);f.append(u);h.append(v)
        cost=lambda x,y:(f[x]-f[y])*(h[x]-h[y])
        defect=cost(a,d)+cost(b,c)-cost(a,c)-cost(b,d)
        assert defect==(f[b]-f[a])*(h[d]-h[c])+(h[b]-h[a])*(f[d]-f[c])>=0
        add('independent_mixed_monotone_monge_identities')
    K=reserve((1,0),1)
    assert K[0][0]*K[1][1]<K[0][1]**2
    add('entrywise_positive_not_PSD_boundary')
    low=reserve((0,1,3,2),1);high=reserve((0,1,3,2),2)
    assert low[0][2]-high[0][2]==-4
    add('signed_rank_atom_boundary_tail_positivity_only')
    for _ in range(120):
        M=rng.choice([2,4,8]);x=tuple(rng.sample(range(M),M));g=rng.randrange(1,M+1)
        a=[rng.randrange(0,8) for i in range(M)]
        if not sum(a):a[0]=1
        weights=[F(z,sum(a)) for z in a];fields=rank_fields(x)
        v=tuple(sum((weights[t]*fields[t][i] for t in range(M)),F(0)) for i in range(M))
        y=pass_literal(x,g)[0];after=rank_fields(y)
        expected=tuple(sum((weights[t]*after[t][i] for t in range(M)),F(0)) for i in range(M))
        assert real_step(v,g)==expected
        add('whole_monotone_rank_cone_actual_path_commutation')
    result=dict(status='passed',counts=A,lean_verified=False,
                scope='positive rank-pair ordinary actual-orbit reserves; no independent-rank maximization or PSD claim')
    Path('scratch-root-positive-rank-residue-kernel-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
