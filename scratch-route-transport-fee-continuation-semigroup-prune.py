"""Exact retained-semigroup pruning for weighted smooth words, gap law only."""
import heapq,importlib.util
from pathlib import Path

def apery(q,gens):
 d=[10**30]*q;d[0]=0;H=[(0,0)]
 while H:
  v,r=heapq.heappop(H)
  if v!=d[r]:continue
  for g in gens:
   s=(r+g)%q;w=v+g
   if w<d[s]:d[s]=w;heapq.heappush(H,(w,s))
 return d
for k in range(4,16):
 q=1<<k;rows={}
 for name in ['smooth-directed','degree-directed','degree3-directed','degree-ascending-directed']:
  ss=importlib.util.spec_from_file_location(name,Path(__file__).with_name('scratch-route-transport-fee-continuation-'+name+'.py'));m=importlib.util.module_from_spec(ss);ss.loader.exec_module(m)
  gens=[q+1];ap=apery(q,gens);kept=[]
  for g in m.word(q):
   if g>=ap[g%q]:continue
   assert all(h>=ap[h%q] for h in [2*g,3*g])
   kept.append(g);gens.append(g);ap=apery(q,gens)
  rows[name]=(len(m.word(q)),len(kept),max(ap)-q+1)
 print(q,rows,flush=True)
