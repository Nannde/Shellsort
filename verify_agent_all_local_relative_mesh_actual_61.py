"""Actual atom entropy under relative record mesh on all-local gap words."""

from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import random
import subprocess

from verify_agent_all_local_drift_obstruction_61 import phase_size, distance
from verify_agent_atom_record_fragmentation_61 import atom, emit, modelpass
from verify_agent_budget_guarded_extraction_61 import sortpass


def phi(atoms):
    return math.fsum(count*2*h*math.log(2*h) for h,count in atoms.items() if h)


def counterpass(atoms,q):
    out=Counter();w=0
    for h,count in atoms.items():
        if h<q:out[h]+=count;continue
        a,eta=divmod(h,q)
        w+=count*q*a*(a+1)//2
        if eta:out[eta]+=(a+1)*count
        if q-eta-1:out[q-eta-1]+=a*count
    return out,w


def relative_epsilon(word,H,L):
    records=[H+1]+[q for q in word if L<=q<=H]
    assert records[-1]==L
    return max(Fraction(a-b,b) for a,b in zip(records,records[1:]))


def entropy_case(n,word,L,totals):
    H=n//2
    epsilon=relative_epsilon(word,H,L)
    assert epsilon<=Fraction(1,6) and L*epsilon>=1
    coefficient=7*float(epsilon)*math.log(4*math.e/(3*float(epsilon)))
    atoms=Counter({H:1});initial=phi(atoms);prefix_w=0
    for q in word:
        if q<L:break
        old=phi(atoms)
        for h in atoms:
            if h>=q:
                assert h<2*q and (h-q)*epsilon.denominator <= epsilon.numerator*q
        atoms,w=counterpass(atoms,q)
        new=phi(atoms)
        assert old-new<=coefficient*w+1e-10*max(old,1)
        assert max(atoms,default=0)<q
        prefix_w+=w
        totals['relative_mesh_prefix_passes']+=1
    assert max(atoms,default=0)<L
    assert phi(atoms)<=2*H*math.log(2*L)+1e-9
    drop=initial-phi(atoms)
    proved=2*H*math.log(H/L)/coefficient
    assert coefficient*prefix_w>=drop-1e-8
    assert prefix_w>=proved-1e-8
    totals['actual_relative_mesh_cases']+=1
    return dict(N=n,L=L,epsilon=str(epsilon),actual_prefix_moves=prefix_w,
                entropy_lower_expression=proved)


def checked_phase(M,rng):
    r=phase_size(M);J=M//2
    b=math.ceil(4*J*math.log(r+1)/r)
    for _ in range(100):
        raw=rng.sample(range(J,M),r)
        selected=sorted(raw)
        empties=[selected[0]-J]+[v-u-1 for u,v in zip(selected,selected[1:])]+[M-1-selected[-1]]
        if max(empties)>=b:continue
        good=True
        for d in range(2,J+1):
            total=0
            for g in raw:
                total+=distance(g,d)
                if 4*total>d:break
            else:good=False;break
        if good:
            return selected,b,max(empties)
    raise AssertionError('combined finite phase sampling did not succeed')


def refined_word(n,rng,totals):
    gaps=set(range(1,256));phases={}
    for j in range(8,n.bit_length()):
        M=1<<j
        selected,b,empty=checked_phase(M,rng)
        assert len(selected)==len(set(selected))==phase_size(M)
        band=sorted(set(selected)|{M//2,3*M//4,M-1})
        assert max(v-u for u,v in zip(band,band[1:]))<=b
        gaps.update(band)
        phases[M]=dict(selected=selected,empty_limit=b,actual_max_empty=empty)
        totals['combined_actual_phase_sets']+=1
    return sorted(gaps,reverse=True),phases


def source_upper(n,word,blocks,totals):
    atoms=Counter(h for h in blocks if h)
    initial_mass=sum(h*count for h,count in atoms.items());cost=0
    assert len(emit(blocks))==n and initial_mass<=n//2
    for q in word:
        assert all(h<2*q for h in atoms if h>=q)
        before=sum(h*count for h,count in atoms.items())
        atoms,w=counterpass(atoms,q)
        assert w<=before<=initial_mass
        assert sum(h*count for h,count in atoms.items())<=before
        cost+=w
    budget=sum(n-q for q in word)
    assert cost<=initial_mass*sum(q<=initial_mass for q in word)<=budget
    totals['actual_atom_class_upper_cases']+=1
    return cost


def numerical_cases(n,word,block_lists,totals):
    sources={f'atom_source_{j}':emit(blocks) for j,blocks in enumerate(block_lists)}
    payload=f'{n} {len(word)} {len(sources)}\n'+' '.join(map(str,word))+'\n'
    payload+='\n'.join(name+' '+' '.join(map(str,x)) for name,x in sources.items())+'\n'
    exe=Path('scratch_agent_all_local_actual_source_runner_61.exe').resolve()
    output=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout
    costs={line.split()[0]:int(line.split()[1]) for line in output.splitlines()}
    for j,blocks in enumerate(block_lists):
        predicted=source_upper(n,word,blocks,totals)
        assert costs[f'atom_source_{j}']==predicted
        totals['full_numerical_atom_orbits']+=1
    return costs


def saved_full_states(n,word,totals):
    blocks=[n//2];x=atom(n//2)
    for q in word:
        blocks,w=modelpass(blocks,q)
        x,_,actual_w,_=sortpass(x,q)
        assert actual_w==w and x==emit(blocks)
        totals['saved_full_numerical_state_passes']+=1


def probability_parameters(totals):
    for j in range(8,2049):
        logarithm=j*math.log(2)
        r=math.ceil(max(128,16*logarithm/math.log(logarithm)))
        drift=r*(7/8)**r+math.exp(logarithm+r*(math.log(4)-0.5*math.log(r)))
        mesh=(r+1)**-3
        assert drift+mesh<1
        totals['combined_existence_parameters']+=1


def main():
    totals=Counter();probability_parameters(totals)
    saved=json.loads(Path('scratch-agent-all-local-drift-obstruction-audit-61.json').read_text())
    words=[(1024,saved['concrete_word'])];phase_artifacts={}
    rng=random.Random(61217)
    for n in (4096,16384):
        word,phases=refined_word(n,rng,totals);words.append((n,word));phase_artifacts[n]=phases
    saved_full_states(1024,words[0][1],totals)
    rows=[];numerical_rows=[]
    for n,word in words:
        for denominator in (4,8,16):
            rows.append(entropy_case(n,word,n//denominator,totals))
        block_lists=[[n//2], [n//4,n//8,n//16]+[0]*(n//8)]
        costs=numerical_cases(n,word,block_lists,totals)
        numerical_rows.append(dict(N=n,budget=sum(n-q for q in word),actual_source_costs=costs))
    result=dict(all_checks_passed=True,summary=dict(totals),relative_mesh_rows=rows,
                numerical_source_rows=numerical_rows,refined_phase_sets=phase_artifacts,
                refined_words={str(n):word for n,word in words if n!=1024})
    Path('scratch-agent-all-local-relative-mesh-actual-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(dict(totals),sort_keys=True))
    print(json.dumps(rows,indent=2))
    print(json.dumps(numerical_rows,indent=2))


if __name__=='__main__':main()
