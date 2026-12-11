from pathlib import Path
import importlib.util,json
s=importlib.util.spec_from_file_location('maj',Path(__file__).with_name('scratch-route-word-selection-majorization.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import _ideal
out={'binary_states_passes':0,'nontrivial_diffusions':0,'strict_convex_square_drops':0}
for q in range(2,8):
 G=graph_at_modulus((q,q+1),(),max_states=4000,max_work=100000000)
 c=q*(q-1)
 for a in G['states']:
  for g in range(max(1,c//2),c+q):
   if not _ideal(a,(2*g,3*g)):continue
   d=m.diffusion(a,g);z=d['before'];zp=d['after']
   assert sum(z)==sum(zp)==q+1
   zs=sorted(z,reverse=True);ps=sorted(zp,reverse=True)
   assert all(sum(zs[:j])>=sum(ps[:j]) for j in range(1,q+1))
   before=sum(x*x for x in z);after=sum(x*x for x in zp)
   assert before>=after
   out['binary_states_passes']+=1
   out['nontrivial_diffusions']+=int(z!=zp)
   out['strict_convex_square_drops']+=int(before>after)
out['status']='PASS'
Path(__file__).with_name('scratch-route-word-selection-majorization-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
