"""Exact refresh sweeps of one fixed circle dictionary; finite diagnostics only."""
from fractions import Fraction as F
from math import lcm
import json
import argparse
import time
from scratch_root_oct26_integer_scaled_profile import IntProfile


def run(points,sweeps=4,max_pieces=20000):
    points=list(dict.fromkeys(map(F,points)))
    D=lcm(*(x.denominator for x in points))
    state=IntProfile(D)
    rows=[]
    actions=0
    start=time.monotonic()
    for sweep in range(1,sweeps+1):
        for x in points:
            big=state.scaled(6)
            r=int(x*big.D)
            h=min(big.value(2*r)//2,big.value(3*r)//3)
            if h<=big.value(r):
                continue
            state=big.acquire(r,h)
            actions+=1
            if len(state.starts)>max_pieces:
                return dict(status='UNKNOWN',reason='piece limit',completed=rows,
                            actions=actions,pieces=len(state.starts),seconds=time.monotonic()-start)
        C,mass=state.stats()
        row=dict(sweep=sweep,actions=actions,C=str(F(C,state.D)),
                 pieces=len(state.starts),seconds=time.monotonic()-start)
        rows.append(row)
        print(json.dumps(row),flush=True)
    return dict(status='FINITE_PREFIX_ONLY',dictionary_size=len(points),D=D,
                completed=rows,scope='no convergence rate or asymptotic improvement inferred')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('input')
    p.add_argument('output')
    p.add_argument('--sweeps',type=int,default=4)
    args=p.parse_args()
    c=json.load(open(args.input,encoding='utf-8'))
    c=c.get('certificate',c)
    result=run(c['points'],args.sweeps)
    with open(args.output,'w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result))
