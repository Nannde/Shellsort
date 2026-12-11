"""Full finite raw-key execution and actual original-core coordinates."""
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import json
import subprocess

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec);spec.loader.exec_module(candidate)


def main():
    cpp=ROOT/'scratch_root_coherent_sawtooth_finite_runner.cpp';exe=cpp.with_suffix('.exe')
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True)
    data=[]
    for H in [8,10,12,16,20]:
        for n in [1<<H,(1<<(H-1))+1]:
            word,params=candidate.candidate(n)
            payload=f'{n} {len(word)}\n'+' '.join(map(str,word))+'\n'
            row=json.loads(subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout)
            assert row['H']==H and sum(row['passMoves'])==row['moves']
            assert all(w>=c for w,c in zip(row['passMoves'],row['protectedPassMoves']))
            row.update(word=word,parameters=params,scans=sum(n-q for q in word),
                       protectedMoves=sum(row['protectedPassMoves']),
                       scope='Literal finite arrays via chain inversion/output, exact original central positions; no periodic finite upper.')
            data.append(row)
            (ROOT/'scratch-root-coherent-sawtooth-finite-probe.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
            print(json.dumps({k:v for k,v in row.items() if k not in ['word','parameters','passMoves','passComparisons','protectedPassMoves']}),flush=True)


if __name__=='__main__':main()
