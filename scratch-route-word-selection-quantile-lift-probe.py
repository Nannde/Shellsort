from pathlib import Path
from collections import defaultdict
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('u',Path('scratch-route-word-selection-underload.py'));u=module_from_spec(s);s.loader.exec_module(u)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import _ideal

def frontiers(a,R):
 q=len(a);B={r+q*j for r in range(q) for j in range(a[r])}
 return tuple(j+R*sum(x%R==j for x in B) for j in range(R))
counts=[0,0];bad=[None,None]
for q in range(2,8):
 R=q+1;G=graph_at_modulus((q,q+1),(),max_states=4000,max_work=100000000);c=q*(q-1)
 for a in G['states']:
  f=frontiers(a,R)
  for g in range(max(1,c//2),c+q):
   for r in range(q):
    raw=tuple(x+int(i==r) for i,x in enumerate(a))
    if not _ideal(raw,(q,R,2*g,3*g)):continue
    d=u.underload_pass(a,r,g)
    if not (d['moves'] or d['right']):continue
    side=int(d['right']);counts[side]+=1;k=d['residue'];common=d['normalization'];b=tuple(x+common for x in d['state']);fp=frontiers(b,R)
    old=defaultdict(list);new=defaultdict(list);p=r+q*a[r];np=p-g*d['moves']+g*d['right']
    for v in f:
     if v!=p:old[v%g].append((p-v)%q)
    for v in fp:
     if v!=np:new[v%g].append((np-v)%q)
    assert {x:len(v) for x,v in old.items()}=={x:len(v) for x,v in new.items()}
    for x in old:
     aa=sorted(old[x]);bb=sorted(new[x]);ok=all(y<=x for x,y in zip(aa,bb)) if not side else all(y>=x for x,y in zip(aa,bb))
     if not ok and bad[side] is None:bad[side]=dict(q=q,a=a,r=r,g=g,old=f,new=fp,chain=x,oldd=aa,newd=bb)
print('counts',counts,'counter',bad)
