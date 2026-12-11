"""Exploratory exact same-word marker fees; no bound inferred from samples."""
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
from random import Random
import numpy as np

s = spec_from_file_location('directed', Path(__file__).with_name('scratch-route-transport-fee-continuation-degree-directed.py'))
D = module_from_spec(s)
s.loader.exec_module(D)

def all_holes(q):
    return [g for g in range(q*(q-1)-1,q-1,-1) if g//q < g%q]

def sample(q,trials=12):
    rng=Random(817+q); ww=all_holes(q); best=None
    for k in range(trials):
        z=np.zeros(q,dtype=np.int64)
        if k==0:
            z[q//2:]=2; z[-1]+=1
        elif k==1:
            z[0]=q+1
        else:
            support=rng.sample(range(q),rng.randint(1,min(q,10)))
            for _ in range(q+1):z[rng.choice(support)]+=1
        fees=D.trace(D.counts(z),ww)
        val=int(max(fees[z>0]))
        if best is None or val>best['fee']:
            best=dict(q=q,fee=val,passes=len(ww),trial=k,chips=z.tolist())
    print(best,flush=True)
    return best

if __name__=='__main__':
    import sys
    for q in map(int,sys.argv[1:] or [16,32,64,128]): sample(q)
