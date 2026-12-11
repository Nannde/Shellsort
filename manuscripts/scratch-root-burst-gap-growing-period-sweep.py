"""Full finite burst words versus growing residue periods; exploration only."""
from pathlib import Path
import importlib.util
import json
import random

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)


def main():
    runner=ROOT/'scratch_root_burst_gap_candidate_runner.exe'
    results=[]
    for H in [16,18,20]:
        n=1<<H;Q,params=c.candidate(n)
        cases=[]
        for t in [4,6,8,10,12,H//2,H-4]:
            d=1<<t
            if d>=n:continue
            permutations=[('increasing',list(range(d))),
                          ('bitreverse',[int(f'{i:0{t}b}'[::-1],2) for i in range(d)])]
            pi=list(range(d));random.Random(332+t).shuffle(pi)
            permutations.append(('random',pi))
            for name,pi in permutations:
                x=[pi[i%d]*(n//d)+i//d for i in range(n)]
                cases.append((f'residue-{d}-{name}',x))
        rows=c.run_batch(runner,n,Q,cases)
        worst=max(rows,key=lambda z:z['C'])
        row=dict(n=n,H=H,gaps=Q,parameters=params,rows=rows,
                 worstInput=worst['input'],worstW=worst['W'],worstC=worst['C'],
                 B=worst['B'],movesToScans=worst['W']/worst['B'])
        results.append(row)
        print(json.dumps({k:v for k,v in row.items()
                          if k not in ('gaps','parameters','rows')}),flush=True)
    (ROOT/'scratch-root-burst-gap-growing-period-sweep.json').write_text(
        json.dumps(dict(rows=results,scope='Exact finite actual orbits; no asymptotic upper proof.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
