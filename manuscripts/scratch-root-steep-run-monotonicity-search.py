"""Try a real retained-prefix counterexample to steep-run count contraction."""
from pathlib import Path
import json
import random
from scratch_root_fast_affine_pass import step


def inventory(v,q):
    d=len(v);edges=[v[a]-v[(a-1)%d]>q for a in range(d)]
    cut=edges.index(False);ls=[];length=0
    for j in range(1,d):
        if edges[(cut+j)%d]:length+=1
        else:ls.append(length);length=0
    ls.append(length)
    return sum(l*(l+1)//2 for l in ls),ls


def main():
    rng=random.Random(20261011335);checks=0;found=[]
    for d in [4,8,16,32]:
        q=8*d-1;p=2*q+1
        for _ in range(3000):
            permutation=list(range(d));rng.shuffle(permutation)
            lifts=[rng.randrange(-16,17) for a in range(d)];lifts[-1]-=sum(lifts)
            v=[permutation[a]-a+d*lifts[a] for a in range(d)]
            v,L0,S0=step(v,p)
            g=rng.randrange(q+1,p)
            before,run0=inventory(v,q)
            out,L,S=step(v,g);after,run1=inventory(out,q);checks+=1
            assert all(p+out[(a+p)%d]-out[a]>0 for a in range(d))
            if after>before:
                z=dict(d=d,q=q,p=p,g=g,original=v,output=out,
                       before=before,after=after,beforeRuns=run0,afterRuns=run1,
                       actualMoves=L,prefixCost=L0)
                found.append(z);print(json.dumps(z),flush=True)
                break
    result=dict(checks=checks,counterexamples=found,
                scope='Actual complete g-pass after retained p; local count only.')
    Path('scratch-root-steep-run-monotonicity-search.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(checks=checks,found=len(found))))


if __name__=='__main__':main()
