"""Rejected fresh candidate, kept only to identify its precise scope.

The two-band rotation family supplied by root has expected fee
Omega(q log q): sorted sampled endpoints assign very low thresholds
to a linear number of early high columns, exposing no low right
competitors. This script is not a claimed initial-bank construction.
"""
import random, math, json, argparse
from scratch_root_oct19_variational_threshold_probe import at_field

def run(q,n,draws,seed):
    rng=random.Random(seed); worst=(-1,None)
    for _ in range(n):
        p=rng.sample(range(2*q),2*q)
        l=[min(p[i],p[q+i]) for i in range(q)]
        r=[max(p[i],p[q+i]) for i in range(q)]
        total=0.
        for z in range(draws):
            t=sorted((l[i] if rng.randrange(2)==0 else r[i])+1 for i in range(q))
            total+=at_field(l,r,t,cost=0)
        average=total/draws/q
        if average>worst[0]:worst=(average,dict(left=l,right=r))
    return dict(q=q,n=n,draws=draws,worst=worst)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=int)
    p.add_argument('--n',type=int,default=200);p.add_argument('--draws',type=int,default=20)
    p.add_argument('--seed',type=int,default=191019727)
    a=p.parse_args();print(json.dumps(run(a.q,a.n,a.draws,a.seed)))
