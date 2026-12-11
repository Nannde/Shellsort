from pathlib import Path
import importlib.util,json,random
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-word-selection-general-chip-diffusion.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
from scratch_root_anchored_rank_transfer import _ideal
rng=random.Random(20261018);out={'general_diffusions':0,'literal_binary_passes':0,'paired_coarsenings':0,'commuting_even_passes':0}
for q in range(2,17):
 for b in range(1,9):
  for it in range(30):
   z=[0]*q
   for _ in range(b*q+1):z[rng.randrange(q)]+=1
   a=[0]
   for r in range(1,q):a.append(a[-1]+b-z[r])
   k=min(a);a=tuple(x-k for x in a)
   g=rng.randrange(max(1,(b*q*(q-1)+1)//2),b*q*(q-1)+q+1)
   d=m.binary_pass(a,g,b);out['general_diffusions']+=1
   B={r+q*j for r in range(q) for j in range(a[r])}
   I={x-g for x in B if x>=g and x-g not in B};Bp=(B|I)-{x+g for x in I}
   literal=tuple(sum(x%q==r for x in Bp) for r in range(q))
   assert literal==d['output'];out['literal_binary_passes']+=1
   if q%2==0:
    ae,ao=m.coarsen(a,b);out['paired_coarsenings']+=1
    ge=2*((g+1)//2);fine=m.binary_pass(a,ge,b)['output']
    de=m.binary_pass(ae,ge//2,2*b)['output'];do=m.binary_pass(ao,ge//2,2*b)['output']
    assert fine[::2]==de and fine[1::2]==do
    out['commuting_even_passes']+=1
out['status']='PASS';Path(__file__).with_name('scratch-route-word-selection-general-chip-diffusion-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
