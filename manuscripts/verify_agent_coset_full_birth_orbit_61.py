"""Complete same-word adversarial orbits; no repeated drift-modulus checks."""
from fractions import Fraction
import json
from pathlib import Path
import subprocess


def main():
    saved=json.loads(Path('scratch-agent-coset-far-birth-diagnostic-audit-61.json').read_text())
    n=saved['N'];q=saved['q'];K=saved['K'];word=saved['word'];budget=saved['full_word_budget']
    assert budget==sum(n-h for h in word)
    cpp=Path('scratch_agent_coset_full_birth_orbit_61.cpp');exe=cpp.with_suffix('.exe').resolve()
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True,capture_output=True,text=True)
    rows=[]
    for mode in (3,0,1,2):
        payload=f'{n} {q} {K} {mode} 16 {len(word)}\n'+' '.join(map(str,word))+'\n'
        p=subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        p.stdin.write(payload);p.stdin.close();bands=[];passes=[];total=None
        for line in p.stdout:
            parts=line.split()
            if parts[0]=='BAND':
                names=['M','passes','paid_passes','moves','Fdrop','birth','near_birth','far_birth','turning_credit']
                row=dict(zip(names,map(int,parts[1:10])))
                for key,value in zip(['normalized_depletion','normalized_birth','normalized_near','normalized_far'],parts[10:14]):row[key]=float(value)
                row['F_after']=int(parts[14]);bands.append(row)
                print(f'mode {mode}, band {row["M"]}, moves {row["moves"]}, normalized far {row["normalized_far"]:.3f}',flush=True)
            elif parts[0]=='PASS':
                names=['q','moves','Fdrop','birth','near_birth','far_birth','turning_credit','F_after']
                row=dict(zip(names,map(int,parts[1:])))
                assert Fraction(row['Fdrop']+2*row['birth'],row['q'])-row['turning_credit']==row['moves']
                passes.append(row)
            elif parts[0]=='TOTAL':
                total=dict(zip(['mode','source_fnv64','initialF','moves','turning_credit'],map(int,parts[1:6])))
                for key,value in zip(['normalized_depletion','normalized_birth','normalized_near','normalized_far'],parts[6:]):total[key]=float(value)
        returncode=p.wait();error=p.stderr.read();assert returncode==0,(returncode,error)
        assert total is not None and total['mode']==mode
        prior=next(r for r in saved['rows'] if r['mode']==mode)
        assert total['source_fnv64']==prior['source_fnv64']
        target=next(r for r in passes if r['q']==q)
        assert target['moves']==prior['target_moves'] and target['far_birth']==prior['far_birth']
        exact_depletion=sum((Fraction(r['Fdrop'],r['q']) for r in passes),Fraction())
        exact_birth=sum((Fraction(r['birth'],r['q']) for r in passes),Fraction())
        exact_far=sum((Fraction(r['far_birth'],r['q']) for r in passes),Fraction())
        exact_near=exact_birth-exact_far
        assert exact_depletion+2*exact_birth-total['turning_credit']==total['moves']
        assert exact_near<=2*budget and exact_far<=total['moves']
        assert sum(r['moves'] for r in bands)==total['moves']
        total['W_over_B']=total['moves']/budget;total['far_over_B']=float(exact_far/budget)
        rows.append(dict(total=total,bands=bands,paid_passes=passes,
                         exact_normalized_depletion=str(exact_depletion),exact_normalized_birth=str(exact_birth),
                         exact_normalized_near=str(exact_near),exact_normalized_far=str(exact_far)))
        # Preserve completed modes while other modes are still running.
        result=dict(all_checks_passed=True,N=n,q=q,K=K,word_passes=len(word),budget=budget,completed_modes=[r['total']['mode'] for r in rows],
                    rows=rows,scope='finite complete orbits; no asymptotic extrapolation')
        Path('scratch-agent-coset-full-birth-orbit-audit-61.json').write_text(json.dumps(result,indent=2))
        print(json.dumps(total),flush=True)


if __name__=='__main__':main()
