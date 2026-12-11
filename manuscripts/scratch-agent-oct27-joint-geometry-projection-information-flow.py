"""Exact chain-rule flow of ONE original parameter law through actual dyadic projections."""
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
from collections import Counter
from math import log2
from pathlib import Path
import json
s=spec_from_file_location('m','scratch-agent-oct27-joint-geometry-common-law-service-search.py');m=module_from_spec(s);s.loader.exec_module(m)
def entropy(C):
 n=sum(C.values());return log2(n)-sum(v*log2(v) for v in C.values())/n

def profile(law,K,cache):
 total=sum(law.values());h=[0.];images=[]
 for j in range(K+1):
  C=Counter();table={}
  for v,n in law.items():
   key=v,1<<j
   if key not in cache:cache[key]=m.fast(v,1<<j)
   z,_=cache[key];C[z]+=n;table[v]=z
  images.append(table)
  if j:h.append(entropy(C))
 for j in range(K):
  for v in law:
   assert m.fast(images[j+1][v],1<<j)[0]==images[j][v]
 assert abs(h[-1]-entropy(law))<1e-9
 atoms=[h[j+1]-h[j] for j in range(K)];assert min(atoms)>-1e-9
 return h,atoms,images

def main():
 rows=[];checks=0
 for K,word in ((3,[5,3,10,10,5,2,9,1]),(4,[11,25,5,3,30,4,14,21,30,1]),(5,[35,3,15,24,56,1])):
  law=m.initial(K);cache={};h,a,images=profile(law,K,cache)
  assert all(abs(a[j]-(K-j-1))<1e-9 for j in range(K))
  events=[];q=1<<K
  for g in word:
   nxt=Counter();actual={};W=0
   for v,n in law.items():
    if (v,g) not in cache:cache[v,g]=m.fast(v,g)
    z,w=cache[v,g];nxt[z]+=n;actual[v]=z;W+=n*w
   hp,ap,newimages=profile(nxt,K,cache);flux=[hp[j]-h[j] for j in range(K+1)]
   val=(g&-g).bit_length()-1
   for j in range(min(K,val)+1):
    for v in law:assert images[j][v]==newimages[j][actual[v]]
    assert abs(flux[j])<1e-9;checks+=1
   for j in range(K):assert abs(ap[j]-a[j]-flux[j+1]+flux[j])<1e-9;checks+=1
   assert flux[-1]<=1e-9
   events.append(dict(g=g,mean_move_density=W/(q*sum(law.values())),profile_before=h,profile_after=hp,atoms_before=a,atoms_after=ap,flux=flux))
   law=nxt;h,a,images=hp,ap,newimages
  assert len(law)==1
  rows.append(dict(K=K,word=word,events=events))
 Path('scratch-agent-oct27-joint-geometry-projection-information-flow-audit.json').write_text(json.dumps(dict(histories=len(rows),identity_checks=checks,scope='Exact state maps and integer sample multiplicities; entropy displays use floating logarithms. No universal flow-cost bound claimed.',rows=rows),indent=2),encoding='utf-8')
 print(json.dumps(dict(histories=len(rows),identity_checks=checks,initial_atoms=[r['events'][0]['atoms_before'] for r in rows])))
if __name__=='__main__':main()
