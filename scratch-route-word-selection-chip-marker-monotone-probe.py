from pathlib import Path
import importlib.util
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import _ideal
s=importlib.util.spec_from_file_location('m',Path('scratch-route-word-selection-majorization.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
s=importlib.util.spec_from_file_location('u',Path('scratch-route-word-selection-underload.py'));u=importlib.util.module_from_spec(s);s.loader.exec_module(u)
n=[0,0];eq=[0,0]
for q in range(2,8):
 G=graph_at_modulus((q,q+1),(),max_states=4000,max_work=100000000);c=q*(q-1)
 for a in G['states']:
  z=m.chips(a)
  for g in range(max(1,c//2),c+q):
   d=m.diffusion(a,g);zp=d['after']
   for r in range(q):
    raw=tuple(x+int(i==r) for i,x in enumerate(a))
    if not _ideal(raw,(q,q+1,2*g,3*g)):continue
    ee=u.underload_pass(a,r,g);rr=ee['residue']
    if ee['moves']:
     assert zp[rr]>=z[r];n[0]+=1;eq[0]+=zp[rr]==z[r]
    if ee['right']:
     assert zp[rr]<=z[r];n[1]+=1;eq[1]+=zp[rr]==z[r]
print(n,eq)
