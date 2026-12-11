from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('P','scratch-route-inverse-pressure-hook-samples.py');P=module_from_spec(s);s.loader.exec_module(P)
from scratch_root_anchored_rank_transfer import _edge_fee
from random import Random
r=Random(91);checked=0
for q in [4,8,16]:
 w=P.W.build(q,q+1)['word']
 for _ in range(30):
  z=[0]*(q+1)
  for i in range(q):z[r.randrange(q+1)]+=1
  a=P.chips_to_counts(z)
  for k in range(q):
   b=list(a);b[k]+=1
   if not all(b[(s+q+1)%q]<=b[s]+(s+q+1)//q for s in range(q)):continue
   f,_=P.fee(a,k,w);v=_edge_fee(a,k,w)[0]
   assert f==v,(q,a,k,f,v);checked+=1
print(dict(checked=checked,status='exact fee matches independent numeric-set complete insertion'))
