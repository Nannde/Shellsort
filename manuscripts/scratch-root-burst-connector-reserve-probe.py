"""Whole actual candidate execution on the §340 source, never reset midword."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import hashlib
import importlib.util
import json
import subprocess

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly','scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def main():
    cpp=ROOT/'scratch_root_burst_connector_reserve_runner.cpp'
    exe=cpp.with_suffix('.exe')
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],
                   check=True,capture_output=True)
    rows=[]
    for n in [128,512,2048,8192,32768,131072,524288,1048576]:
        m=1<<((isqrt(n//2)+1).bit_length()-1)
        k=m-1
        word,params=candidate.candidate(n)
        payload=f'{n} {k} {len(word)}\n'+' '.join(map(str,word))+'\n'
        answer=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True)
        row=json.loads(answer.stdout)
        base=k*(n//k)
        exact=F(base*(k*k-1),6)-F(k*(k*k-1)*(k-2),24)
        assert row['initialInversions']==exact
        assert sum(row['passMoves'])==row['W']
        assert sum(row['inversionDrops'])==exact
        assert row['B']==sum(n-q for q in word)
        row['gaps']=word
        row['parameters']=params
        row['moveScanRatio']=float(F(row['W'],row['B']))
        row['comparisonScanRatio']=float(F(row['C'],row['B']))
        first=next((i for i,(q,w) in enumerate(zip(word,row['passMoves'])) if w and q>=k),None)
        row['firstEffectiveConnector']=None if first is None else dict(
            q=word[first],moves=row['passMoves'][first],drop=row['inversionDrops'][first],
            residual=row['remainingInversions'][first],
            reserveRemovedFraction=str(F(row['inversionDrops'][first],exact)))
        rows.append(row)
        print(json.dumps({key:row[key] for key in ['n','k','W','C','B','moveScanRatio',
                                                 'comparisonScanRatio','firstEffectiveConnector']}),flush=True)
        (ROOT/'scratch-root-burst-connector-reserve-probe.json').write_text(
            json.dumps(dict(rows=rows,runnerSHA256=hashlib.sha256(cpp.read_bytes()).hexdigest(),
                            scope='Finite same-source candidate evidence; no whole-input upper.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
