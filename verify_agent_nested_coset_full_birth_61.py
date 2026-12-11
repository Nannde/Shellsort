"""Nested coset phases: actual full-orbit cleanup experiment, old data read-only."""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import random
import subprocess

from verify_agent_all_local_drift_obstruction_61 import phase_size
from verify_agent_all_local_deterministic_net_actual_61 import valid_drift_subset


def new_phase(M,d,rng,totals):
    J=M//2;r=phase_size(M);b=Fraction(J,r);windows=[]
    for k in range(r):
        a=J+k*J//r;w=(k+1)*J//r-k*J//r
        lo=a+(w+3)//4;hi=a+3*w//4;first=lo+(1-lo)%d
        count=(hi-first)//d+1;assert count>0;windows.append((first,count))
    for attempt in range(200):
        selected=[first+d*rng.randrange(count) for first,count in windows]
        if valid_drift_subset(M,selected):break
    else:raise AssertionError('new finite nested coset phase failed')
    assert len(selected)==len(set(selected))==r and all(g%d==1 for g in selected)
    assert all(4*(v-u)>=b for u,v in zip(selected,selected[1:]))
    assert max([selected[0]-J]+[v-u for u,v in zip(selected,selected[1:])]+[M-selected[-1]])<=2*b
    totals['new_nested_AL3_phase_sets']+=1;totals['new_moduli_checked']+=J-1
    return dict(M=M,d=d,r=r,selected=selected,b=str(b))


def main():
    original=json.loads(Path('scratch-agent-coset-far-birth-diagnostic-audit-61.json').read_text())
    high=json.loads(Path('scratch-agent-coset-quasiuniform-long-insertion-audit-61.json').read_text())['phase_sets']
    cached=json.loads(Path('scratch-agent-coset-full-birth-sweep-audit-61.json').read_text())['new_phase_sets']
    low=json.loads(Path('scratch-agent-atom-two-paid-step-matching-net-audit-61.json').read_text())['phase_sets']
    n=original['N'];q=original['q'];K=original['K'];gaps=set(range(1,256));rng=random.Random(61947)
    totals=Counter();phases={};fresh={}
    for j in range(8,n.bit_length()):
        M=1<<j
        if M==256:row=low[str(M)];d=0
        else:
            d=16 if M>=8192 else 8 if M==4096 else 4 if M>=1024 else 2
            key=f'{M}_{d}'
            if str(M) in high:row=high[str(M)]
            elif key in cached:row=cached[key]
            else:row=new_phase(M,d,rng,totals);fresh[M]=row
            assert all(g%d==1 for g in row['selected'])
        phases[M]=dict(d=d,selected=row['selected']);gaps.update(row['selected']);gaps.update((M//2,3*M//4,M-1))
    word=sorted(gaps,reverse=True);budget=sum(n-h for h in word)
    assert [h for h in word if h>q]==[h for h in original['word'] if h>q]
    # All larger coset moduli are multiples of each current smaller modulus.
    ds=[phases[M]['d'] for M in sorted(phases) if phases[M]['d']]
    assert all(b%a==0 for a,b in zip(ds,ds[1:]))
    cpp=Path('scratch_agent_coset_full_birth_orbit_61.cpp');exe=cpp.with_suffix('.exe').resolve()
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True,capture_output=True,text=True)
    rows=[]
    for mode in (3,0):
        payload=f'{n} {q} {K} {mode} 16 {len(word)}\n'+' '.join(map(str,word))+'\n'
        p=subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        p.stdin.write(payload);p.stdin.close();bands=[];passes=[];total=None
        for line in p.stdout:
            a=line.split()
            if a[0]=='BAND':
                row=dict(zip(['M','passes','paid_passes','moves','Fdrop','birth','near_birth','far_birth','turning_credit'],map(int,a[1:10])))
                for key,value in zip(['normalized_depletion','normalized_birth','normalized_near','normalized_far'],a[10:14]):row[key]=float(value)
                row['F_after']=int(a[14]);row['coset_d']=phases.get(row['M'],{}).get('d',0);bands.append(row)
                print(f'nested mode {mode}, band {row["M"]}, d {row["coset_d"]}, moves {row["moves"]}, far {row["normalized_far"]:.3f}',flush=True)
            elif a[0]=='PASS':
                row=dict(zip(['q','moves','Fdrop','birth','near_birth','far_birth','turning_credit','F_after'],map(int,a[1:])))
                assert Fraction(row['Fdrop']+2*row['birth'],row['q'])-row['turning_credit']==row['moves'];passes.append(row)
            else:
                assert a[0]=='TOTAL';total=dict(zip(['mode','source_fnv64','initialF','moves','turning_credit'],map(int,a[1:6])))
                for key,value in zip(['normalized_depletion','normalized_birth','normalized_near','normalized_far'],a[6:]):total[key]=float(value)
        code=p.wait();error=p.stderr.read();assert code==0,(code,error)
        old=next(r for r in original['rows'] if r['mode']==mode)
        assert total['source_fnv64']==old['source_fnv64']
        target=next(r for r in passes if r['q']==q)
        assert target['moves']==old['target_moves'] and target['far_birth']==old['far_birth']
        dep=sum((Fraction(r['Fdrop'],r['q']) for r in passes),Fraction())
        birth=sum((Fraction(r['birth'],r['q']) for r in passes),Fraction())
        far=sum((Fraction(r['far_birth'],r['q']) for r in passes),Fraction())
        assert dep+2*birth-total['turning_credit']==total['moves'] and birth-far<=2*budget
        total['W_over_B']=total['moves']/budget;total['far_over_B']=float(far/budget)
        rows.append(dict(total=total,bands=bands,paid_passes=passes,exact_depletion=str(dep),exact_birth=str(birth),exact_far=str(far)))
        result=dict(all_checks_passed=True,N=n,q=q,K=K,budget=budget,word_passes=len(word),word=word,
                    phase_sets=phases,new_phase_sets=fresh,summary=dict(totals),rows=rows,
                    scope='finite controlled phase-change experiment; AL3-only, no spectral selection or growth claim')
        Path('scratch-agent-nested-coset-full-birth-audit-61.json').write_text(json.dumps(result,indent=2))
        print(json.dumps(total),flush=True)


if __name__=='__main__':main()
