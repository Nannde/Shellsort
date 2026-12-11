"""Actual prefix-fixed single-source checks for a burst candidate.

Independent principal ideals maximize over tested block lengths. A selected
single worst source then executes the complete numerical word as well.
"""
from pathlib import Path
import importlib.util
import json
import subprocess

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('burst_candidate',
    ROOT/'scratch-root-burst-gap-candidate-experiment.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)


def source(n, gaps, target, length):
    reach=[False]*length;reach[0]=True
    for s in range(1,length):
        reach[s]=any(s>=g and reach[s-g] for g in gaps[:target])
    pattern=[i for i in range(length) if reach[length-1-i]]
    pattern += [i for i in range(length) if not reach[length-1-i]]
    x=list(range(n))
    for start in range(0,n-length+1,length):
        for a,i in enumerate(pattern):x[start+i]=start+a
    assert all(x[i]<x[i+g] for g in gaps[:target] for i in range(n-g))
    return x


def main():
    exe=ROOT/'scratch_root_burst_prefix_ideal_probe.exe'
    runner=ROOT/'scratch_root_burst_gap_candidate_runner.exe'
    rows=[]
    for n in [8192,32768,131072,524288]:
        Q,params=c.candidate(n)
        payload=f'{n} {len(Q)}\n'+' '.join(map(str,Q))+'\n'
        p=subprocess.run([str(exe)],input=payload,text=True,capture_output=True,check=True)
        targets=[json.loads(line) for line in p.stdout.splitlines()]
        best=max(targets,key=lambda z:z['moves'])
        x=source(n,Q,best['targetIndex'],best['blockLength'])
        complete=c.run_batch(runner,n,Q,[('prefix-fixed-principal-ideal',x)])[0]
        assert all(w==0 for w in complete['passMoves'][:best['targetIndex']])
        assert complete['passMoves'][best['targetIndex']]==best['moves']
        row=dict(n=n,gaps=Q,parameters=params,targets=targets,
                 selectedSource=best,completeOrbit=complete,
                 selectedTargetMovesPerN=best['moves']/n,
                 wholeMovesToScans=complete['W']/complete['B'])
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items()
                          if k in ('n','selectedSource','selectedTargetMovesPerN','wholeMovesToScans')}),flush=True)
    (ROOT/'scratch-root-burst-prefix-ideal-probe.json').write_text(
        json.dumps(dict(rows=rows,scope='Finite exact prefix-fixed source probes; no all-input upper/lower.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
