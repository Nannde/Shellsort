"""Finite complete-orbit parameter sweep; validated old phases reused as data."""
from fractions import Fraction
import json
from pathlib import Path
import random
import subprocess

from verify_agent_coset_quasiuniform_long_insertion_61 import coset_phase
from collections import Counter


def run(case,exe,prior):
    n=case['N'];q=case['q'];K=case['K'];d=case['d'];word=case['word'];mode=3
    assert all(h%d in (0,1,d-1) for h in word if h>q)
    assert q%d==1 and K*q<n and 2*K<d
    payload=f'{n} {q} {K} {mode} {d} {len(word)}\n'+' '.join(map(str,word))+'\n'
    output=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout
    bands=[];passes=[];total=None
    for line in output.splitlines():
        p=line.split()
        if p[0]=='BAND':
            row=dict(zip(['M','passes','paid_passes','moves','Fdrop','birth','near_birth','far_birth','turning_credit'],map(int,p[1:10])))
            for key,value in zip(['normalized_depletion','normalized_birth','normalized_near','normalized_far'],p[10:14]):row[key]=float(value)
            row['F_after']=int(p[14]);bands.append(row)
        elif p[0]=='PASS':
            row=dict(zip(['q','moves','Fdrop','birth','near_birth','far_birth','turning_credit','F_after'],map(int,p[1:])))
            assert Fraction(row['Fdrop']+2*row['birth'],row['q'])-row['turning_credit']==row['moves']
            passes.append(row)
        else:
            assert p[0]=='TOTAL'
            total=dict(zip(['mode','source_fnv64','initialF','moves','turning_credit'],map(int,p[1:6])))
            for key,value in zip(['normalized_depletion','normalized_birth','normalized_near','normalized_far'],p[6:]):total[key]=float(value)
    assert total is not None
    depletion=sum((Fraction(p['Fdrop'],p['q']) for p in passes),Fraction())
    birth=sum((Fraction(p['birth'],p['q']) for p in passes),Fraction())
    far=sum((Fraction(p['far_birth'],p['q']) for p in passes),Fraction())
    assert depletion+2*birth-total['turning_credit']==total['moves']
    budget=sum(n-h for h in word);assert birth-far<=2*budget and far<=total['moves']
    total['W_over_B']=total['moves']/budget;total['far_over_B']=float(far/budget)
    main=next(b for b in bands if b['M']==case['base_M'])
    total['main_band_far_fraction']=main['normalized_far']/float(far) if far else 0
    aftermain=sum(b['normalized_far'] for b in bands if b['M']<case['base_M'])
    total['later_band_far_fraction']=aftermain/float(far) if far else 0
    case.update(budget=budget,total=total,bands=bands,paid_passes=passes,exact_normalized_far=str(far))
    print(json.dumps({k:case[k] for k in ('name','N','base_M','d','K','q','budget','total')}),flush=True)
    return case


def main():
    saved=json.loads(Path('scratch-agent-coset-far-birth-diagnostic-audit-61.json').read_text())
    original=saved['word'];high=json.loads(Path('scratch-agent-coset-quasiuniform-long-insertion-audit-61.json').read_text())['phase_sets']
    totals=Counter();rng=random.Random(61943);newphases={};cases=[]
    # Reuse the SAME fully validated word and vary only array length and source.
    for n,d,K in ((131072,4,1),(262144,8,3),(524288,4,1),(524288,8,3)):
        cases.append(dict(name=f'old_word_N{n}_d{d}',N=n,base_M=65536,d=d,K=K,q=saved['q'],word=[h for h in original if h<n]))
    # New high phases are validated once; lower complete-word data are reused.
    for n,base,d,K in ((16384,4096,8,3),(131072,16384,16,7)):
        gaps={h for h in original if h<base//2};basephase=None
        for j in range(base.bit_length()-1,n.bit_length()):
            M=1<<j
            if str(M) in high and all(g%d==1 for g in high[str(M)]['selected']):row=high[str(M)]
            else:
                key=f'{M}_{d}'
                if key not in newphases:newphases[key]=coset_phase(M,d,rng,totals)
                row=newphases[key]
            if M==base:basephase=row['selected']
            gaps.update(row['selected']);gaps.update((M//2,3*M//4,M-1))
        word=sorted(gaps,reverse=True);q=basephase[-1]
        cases.append(dict(name=f'new_word_N{n}_M{base}_d{d}',N=n,base_M=base,d=d,K=K,q=q,word=word))
    cpp=Path('scratch_agent_coset_full_birth_orbit_61.cpp');exe=cpp.with_suffix('.exe').resolve()
    # Compile only the independent full-orbit runner; frozen constructors untouched.
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True,capture_output=True,text=True)
    rows=[]
    for case in cases:
        rows.append(run(case,exe,saved))
        result=dict(all_checks_passed=True,summary=dict(totals),new_phase_sets=newphases,rows=rows,
                    scope='finite complete adversarial trajectories; no fitted growth law')
        Path('scratch-agent-coset-full-birth-sweep-audit-61.json').write_text(json.dumps(result,indent=2))


if __name__=='__main__':main()
