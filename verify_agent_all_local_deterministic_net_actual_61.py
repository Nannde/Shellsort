"""Exact-r/net-augmented all-local words and actual atom entropy payments."""

from collections import Counter
import json
import math
from pathlib import Path
import random

from verify_agent_all_local_drift_obstruction_61 import phase_size, distance
from verify_agent_all_local_relative_mesh_actual_61 import entropy_case, numerical_cases


def valid_drift_subset(M,subset):
    for d in range(2,M//2+1):
        total=0
        for g in subset:
            total+=distance(g,d)
            if 4*total>d:break
        else:return False
    return True


def sample_drift_subset(M,s,rng):
    for _ in range(100):
        out=rng.sample(range(M//2,M),s)
        if valid_drift_subset(M,out):return sorted(out)
    raise AssertionError('finite drift subset sample failed')


def net(M,count):
    J=M//2
    out={J+j*J//count for j in range(count)}
    assert len(out)==count and min(out)==J and max(out)<M
    return out


def band_mesh(M,phase,count):
    band=sorted(set(phase)|{M//2,3*M//4,M-1})
    b=(M//2+count-1)//count
    assert max(v-u for u,v in zip(band,band[1:]))<=b
    return b


def split_phase(M,rng,totals):
    r=phase_size(M);s=(3*r+3)//4;t=r-s
    assert s>=96 and t==r//4 and 5*t>=r
    random_subset=sample_drift_subset(M,s,rng)
    chosen=set(random_subset)|net(M,t)
    for g in range(M//2,M):
        if len(chosen)==r:break
        chosen.add(g)
    assert len(chosen)==r and valid_drift_subset(M,chosen)
    b=band_mesh(M,chosen,t)
    assert b*r<=6*(M//2)
    totals['exact_r_valid_phase_sets']+=1
    return sorted(chosen),dict(r=r,s=s,t=t,random_subset=random_subset,
                               net=sorted(net(M,t)),actual_phase=sorted(chosen),spacing_bound=b)


def probability_parameters(totals):
    for j in range(8,2049):
        x=j*math.log(2)
        r=math.ceil(max(128,16*x/math.log(x)))
        s=(3*r+3)//4;t=r-s
        f=s*(0.5*math.log(s)-math.log(4))
        assert s>=96 and s>=12*x/math.log(x)-1e-9
        assert f>2.25*x
        bound=s*(7/8)**s+math.exp(x-f)
        assert bound<1 and t>=r/5
        totals['split_sample_existence_parameters']+=1


def main():
    totals=Counter();probability_parameters(totals)
    saved=json.loads(Path('scratch-agent-all-local-drift-obstruction-audit-61.json').read_text())
    old_phases={int(M):phase for M,phase in saved['phase_sets'].items()}
    rng=random.Random(61219)
    new_phase_artifacts={};added_phase_artifacts={}
    for j in range(8,15):
        M=1<<j;r=phase_size(M)
        if M not in old_phases:old_phases[M]=sample_drift_subset(M,r,rng)
        original=old_phases[M]
        assert len(original)==r and len(set(original))==r and valid_drift_subset(M,original)
        augmented=set(original)|net(M,r)
        b=band_mesh(M,augmented,r)
        assert b*r<=2*(M//2)
        added_phase_artifacts[M]=dict(original=original,added_net=sorted(net(M,r)),
                                      augmented=sorted(augmented),spacing_bound=b)
        _,new_phase_artifacts[M]=split_phase(M,rng,totals)
        totals['net_augmented_valid_phase_sets']+=1
    words=[]
    for n in (1024,4096,16384):
        for kind in ('added_net','exact_r'):
            gaps=set(range(1,256))
            for j in range(8,n.bit_length()):
                M=1<<j
                phase=(added_phase_artifacts[M]['augmented'] if kind=='added_net'
                       else new_phase_artifacts[M]['actual_phase'])
                gaps.update(phase);gaps.update((M//2,3*M//4,M-1))
            word=sorted(gaps,reverse=True)
            assert all((1<<j) in gaps for j in range(n.bit_length()-1))
            words.append((n,kind,word))
    original_word=set(range(1,256))
    for M in (256,512,1024):
        original_word.update(old_phases[M]);original_word.update((M//2,3*M//4,M-1))
    assert sorted(original_word,reverse=True)==saved['concrete_word']
    rows=[];numeric=[]
    for n,kind,word in words:
        for denominator in (4,8,16):
            row=entropy_case(n,word,n//denominator,totals);row['word_kind']=kind;rows.append(row)
        block_lists=[[n//2],[n//4,n//8,n//16]+[0]*(n//8)]
        costs=numerical_cases(n,word,block_lists,totals)
        numeric.append(dict(N=n,word_kind=kind,word_length=len(word),
                            budget=sum(n-q for q in word),actual_numerical_costs=costs))
    result=dict(all_checks_passed=True,summary=dict(totals),relative_mesh_rows=rows,
                full_numerical_rows=numeric,added_phase_sets=added_phase_artifacts,
                exact_r_phase_sets=new_phase_artifacts,
                words={f'{n}_{kind}':word for n,kind,word in words})
    Path('scratch-agent-all-local-deterministic-net-actual-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(dict(totals),sort_keys=True))
    print(json.dumps(numeric,indent=2))
    print(json.dumps(rows,indent=2))


if __name__=='__main__':main()
