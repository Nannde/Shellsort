"""Finite arbitrary-source search on entire unchanged candidate words.

Every saved source and every pass must be independently literally replayed.
No search result is called the worst input over all permutations.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import subprocess

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def main():
    cpp=ROOT/'scratch_root_burst_unrestricted_source_search.cpp'
    exe=cpp.with_suffix('.exe')
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True)
    rows=[]
    for n in [512,1024,2048,4096]:
        word,params=candidate.candidate(n)
        scans=sum(n-q for q in word)
        for seed in [344061,344062]:
            payload=f'{n} {len(word)} 5000 {seed}\n'+' '.join(map(str,word))+'\n'
            row=json.loads(subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True).stdout)
            assert sorted(row['input'])==list(range(n))
            assert row['moves']==sum(row['passMoves']) and row['comparisons']==sum(row['passComparisons'])
            row.update(word=word,parameters=params,scans=scans,moveScanRatio=str(F(row['moves'],scans)),
                       scope='One saved arbitrary finite input, not exact or asymptotic worst cost.')
            rows.append(row)
            (ROOT/'scratch-root-burst-unrestricted-source-search.json').write_text(
                json.dumps(rows,indent=2),encoding='utf-8')
            print(json.dumps({k:row[k] for k in ['n','seed','iterations','moves','comparisons','scans','moveScanRatio']}),flush=True)


if __name__=='__main__':main()
