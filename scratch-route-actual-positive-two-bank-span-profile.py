"""Same-source rank-span and MA1 pressure profiles for the full two-bank word.
Calibration only; no numerical value is an all-input upper bound.
"""
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
from collections import Counter

s=spec_from_file_location('TB','scratch-route-global-positive-two-bank.py')
TB=module_from_spec(s);s.loader.exec_module(TB)

def run(q):
 B=TB.build(q,q+1);rng=Random(261018+q);rows=[]
 for trial,source in enumerate(TB.samples(q,rng)):
  v=source;byspan=Counter();total=excess=0;phasefees=[]
  for p in B['phases']:
   begin=total
   for g in B['word'][p['start']:p['end']]:
    spans=[]
    for r in range(q):
     lift,t=divmod(r+g,q);delta=v[r]-v[t]-q*lift
     if delta>0:spans.append(delta)
    total+=len(spans);excess+=sum(d-1 for d in spans)
    for d in spans:byspan[(d-1).bit_length()]+=1
    v,paid=TB.matching(v,g);assert paid==len(spans)
   phasefees.append((total-begin)/q)
  rows.append(dict(trial=trial,rho=total/q,excess_per_move=excess/max(total,1),
                   rankspan_dyadic={str(k):v/q for k,v in sorted(byspan.items())},
                   phases=phasefees))
 print(dict(q=q,sources=rows),flush=True)

if __name__=='__main__':
 import sys
 for q in map(int,sys.argv[1:]or['64','256','1024']):run(q)
