from pathlib import Path
import json
from scratch_root_median_compression_marker import dyadic_prefix
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('u',Path('scratch-route-word-selection-underload.py'));u=module_from_spec(s);s.loader.exec_module(u)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import _ideal
counts=[0,0];bad=[None,None]
for q in range(2,7):
 G=graph_at_modulus((q,q+1),(),max_states=1000,max_work=100000000);c=q*(q-1)
 for a in G['states']:
  z=u.chips(a)
  for g in range(max(1,c//2),c+q):
   for r in range(q):
    raw=tuple(x+int(i==r) for i,x in enumerate(a))
    if not _ideal(raw,(q,q+1,2*g,3*g)):continue
    d=u.underload_pass(a,r,g);zp=u.chips(d['state']);rr=d['residue']
    if d['moves']:
     counts[0]+=1
     if zp[(rr+1)%q]>z[(r+1)%q] and bad[0] is None:bad[0]=[q,a,r,g,z,zp,rr]
    if d['right']:
     counts[1]+=1
     if zp[(rr+1)%q]<z[(r+1)%q] and bad[1] is None:bad[1]=[q,a,r,g,z,zp,rr]
print('counts',counts,'counter',bad)
