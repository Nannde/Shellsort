"""Several actual inverse histories with accumulated paid suffix fees.

Beam truncation is heuristic; completeness or upper bounds are not asserted.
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
    cpp=ROOT/'scratch_root_burst_backward_history_search.cpp';exe=cpp.with_suffix('.exe')
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True)
    rows=[]
    for n in [128,256,512,1024,2048]:
        word,params=candidate.candidate(n);scans=sum(n-q for q in word)
        payload=f'{n} {len(word)} 5000 1 344064 8 4\n'+' '.join(map(str,word))+'\n'
        row=json.loads(subprocess.run([str(exe),'beam'],input=payload,text=True,capture_output=True,check=True).stdout)
        assert sorted(row['input'])==list(range(n)) and sum(row['passMoves'])==row['moves']
        row.update(word=word,parameters=params,scans=scans,moveScanRatio=str(F(row['moves'],scans)),
                   scope='One beam-retained actual inverse history; no exhaustive worst-input or complexity claim.')
        rows.append(row)
        (ROOT/'scratch-root-burst-backward-history-beam.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({k:row[k] for k in ['n','moves','scans','moveScanRatio','proposals','legalProposals']}),flush=True)


if __name__=='__main__':main()
