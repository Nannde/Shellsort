"""Exact score search on genuine feasible rank states; no whole-input upper.

Mutation searches alternative original states, not real rank-time edges.
The fitness is exact; floating annealing is used only for search selection.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import math
import random

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('physical_probe',ROOT/'scratch-root-uniform-slack-marker-probe.py')
probe=importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


def rotate_to_zero(a,color):
    k=len(a)
    a=list(a)
    for _ in range((-color) % k):
        a=[a[-1]+1]+a[:-1]
    low=min(a)
    a=[z-low for z in a]
    p=k+1
    sigma=[(r+p)//k+a[r]-a[(r+p) % k] for r in range(k)]
    assert min(sigma)>=0 and sum(sigma)==p and sigma[-1]>0
    return sigma


def score(slack):
    k=len(slack)
    assert slack[-1]>=1
    a=probe.state_from_slack(k,k+1,slack)
    fee,stage=probe.fee(a,0)
    residual=k*fee+k*a[0]-sum(a)
    return residual,fee,a,stage


def main():
    rng=random.Random(20261014342)
    sources=json.loads((ROOT/'scratch-root-uniform-slack-marker-probe.json').read_text())
    results=[]
    for k,steps in [(24,2500),(64,2500),(96,2500),(128,2500),(256,1500)]:
        row=next((r for r in sources if r['k']==k),None)
        if row:
            state=rotate_to_zero(row['witness']['state'],row['witness']['color'])
        else:
            state=probe.random_composition(k,k,rng)
            state[-1]+=1
        current=score(state)
        best=(state[:],current)
        evaluations=1
        for iteration in range(steps):
            candidate=state[:]
            donors=[r for r,z in enumerate(candidate) if z>int(r==k-1)]
            source=rng.choice(donors)
            target=rng.randrange(k)
            if source==target:
                continue
            amount=1 if rng.random()<0.8 else rng.randrange(1,candidate[source]-int(source==k-1)+1)
            candidate[source]-=amount
            candidate[target]+=amount
            answer=score(candidate)
            evaluations+=1
            if answer[0]>best[1][0]:
                best=(candidate[:],answer)
            temperature=max(1,k*(1-iteration/steps)/3)
            if answer[0]>=current[0] or rng.random()<math.exp((answer[0]-current[0])/temperature):
                state,current=candidate,answer
            if iteration and iteration % 500==0:
                state,current=best[0][:],best[1]
        slack,(value,fee,a,stage)=best
        output=dict(k=k,p=k+1,mutationAttempts=steps,exactEvaluations=evaluations,
                    bestVarianceResidual=str(F(value,k)),ratioToK=str(F(value,k*k)),
                    fee=fee,color=0,state=a,slack=slack,stageMarkerFees=stage,
                    scope='Exact pointwise rank-edge adversary; not a repeatable circulation or full-input lower.')
        results.append(output)
        (ROOT/'scratch-root-slack-variance-adversary-search.json').write_text(
            json.dumps(results,indent=2),encoding='utf-8')
        print(json.dumps({key:value for key,value in output.items()
                          if key not in ['state','slack','stageMarkerFees']}),flush=True)


if __name__=='__main__':main()
