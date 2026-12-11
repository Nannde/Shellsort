"""Independent endpoint-birth diagnostics on actual fixed-prefix topological inputs."""
from fractions import Fraction
import json
import math
from pathlib import Path
import random
import subprocess

from verify_agent_all_local_drift_obstruction_61 import phase_size
from verify_agent_all_local_deterministic_net_actual_61 import valid_drift_subset


def main():
    saved=json.loads(Path('scratch-agent-coset-quasiuniform-long-insertion-audit-61.json').read_text())
    witness=saved['actual_witness'];n=witness['N'];q=witness['q'];K=witness['K'];d=16
    high={int(M):row for M,row in saved['phase_sets'].items()}
    gaps=set(range(1,256));low=json.loads(Path('scratch-agent-atom-two-paid-step-matching-net-audit-61.json').read_text())['phase_sets']
    rng=random.Random(61941)
    for j in range(8,n.bit_length()):
        M=1<<j;J=M//2
        if M in high:selected=high[M]['selected']
        elif str(M) in low:selected=low[str(M)]['selected']
        else:
            r=phase_size(M);windows=[]
            for k in range(r):
                a=J+k*J//r;w=(k+1)*J//r-k*J//r
                windows.append((a+(w+3)//4,a+3*w//4))
            for attempt in range(200):
                selected=[rng.randint(a,b) for a,b in windows]
                if valid_drift_subset(M,selected):break
            else:raise AssertionError('finite lower phase failed')
        assert len(selected)==phase_size(M) and valid_drift_subset(M,selected)
        gaps.update(selected);gaps.update((J,3*M//4,M-1))
    word=sorted(gaps,reverse=True);prefix=[h for h in word if h>q]
    assert len(prefix)==witness['prefix_passes']
    budget=sum(n-h for h in word)
    cpp=Path('scratch_agent_coset_far_birth_diagnostic_61.cpp');exe=cpp.with_suffix('.exe').resolve()
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True,capture_output=True,text=True)
    rows=[]
    for mode in range(4):
        payload=f'{n} {q} {K} {len(prefix)} {mode} {d}\n'+' '.join(map(str,prefix))+'\n'
        output=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout.splitlines()
        keys=['mode','prefix_moves','target_moves','target_key_moves','source_fnv64','F_before','F_after',
              'net_transport','birth','near_birth','far_birth','turning_credit','moved_tokens']
        row=dict(zip(keys,map(int,output[0].split())));row['forced_chain_ranks']=list(map(int,output[1].split()))
        assert row['prefix_moves']==0 and row['target_key_moves']==K
        assert (row['F_before']-row['F_after']+2*row['birth'])//q-row['turning_credit']==row['target_moves']
        if mode==0:
            assert row['source_fnv64']==witness['source_fnv64'] and row['target_moves']==witness['target_moves']
        row['normalized_far']=str(Fraction(row['far_birth'],q))
        row['target_far_over_full_budget']=float(Fraction(row['far_birth'],q*budget))
        rows.append(row)
    result=dict(all_checks_passed=True,N=n,q=q,K=K,prefix_passes=len(prefix),full_word_budget=budget,
                word=word,rows=rows,scope='actual target-stage diagnostics; no full-word far total or asymptotic claim')
    Path('scratch-agent-coset-far-birth-diagnostic-audit-61.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k not in ('word','rows')},indent=2))
    print(json.dumps(rows,indent=2))


if __name__=='__main__':main()
