"""Heuristic original-input search, independently replayed whole orbits.

No all-input upper or asymptotic lower inferred from finite search fitness.
"""
from pathlib import Path
import importlib.util
import json
import subprocess

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)


def main():
    cpp=ROOT/'scratch_root_burst_finite_adversary_search.cpp';exe=cpp.with_suffix('.exe')
    subprocess.run([r'C:\msys64\mingw64\bin\g++.exe','-O2','-std=c++17',str(cpp),'-o',str(exe)],check=True,capture_output=True)
    groups=[]
    for n,iterations in [(128,4000),(512,4000),(2048,4000),(8192,1500)]:
        Q,params=c.candidate(n)
        payload=f'{n} {len(Q)} 4 {iterations}\n'+' '.join(map(str,Q))+'\n'
        output=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True)
        rows=[json.loads(s) for s in output.stdout.splitlines()]
        replay=c.run_batch(ROOT/'scratch_root_burst_gap_candidate_runner.exe',n,Q,
                           [(f'optimized-seed-{row["seed"]}',row['original']) for row in rows])
        for row,check in zip(rows,replay):
            assert sorted(row['original'])==list(range(n))
            assert (row['W'],row['C'],row['B'],row['passMoves'])==(check['W'],check['C'],check['B'],check['passMoves'])
        worst=max(rows,key=lambda row:row['C'])
        group=dict(n=n,gaps=Q,parameters=params,rows=rows,
                   worstMovesToScans=worst['W']/worst['B'],
                   worstComparisonsToScans=worst['C']/worst['B'])
        groups.append(group)
        (ROOT/'scratch-root-burst-finite-adversary-search.json').write_text(
            json.dumps(dict(groups=groups,scope='Finite search only; exact original permutation/orbit witness costs independently replayed.'),indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in group.items() if k not in ('gaps','parameters','rows')}),flush=True)


if __name__=='__main__':main()
