"""Fresh one-law complete-word optimization diagnostic, no theorem from numerics."""
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
from collections import Counter
from math import gcd
from random import Random
from fractions import Fraction
from pathlib import Path
import json
s=spec_from_file_location('odd','scratch-agent-oct27-joint-geometry-odd-base-orbits.py');o=module_from_spec(s);s.loader.exec_module(o)

def norm(v):return tuple(x-v[0] for x in v)
def fast(v,g):
 q=len(v);e=gcd(q,g);L=q//e;T=L*g;out=[None]*q;W=0
 for r in range(e):
  pos=[r+t*g for t in range(L)];z=[v[i%q]+q*(i//q) for i in pos];u=[x//T for x in z];mods=[x%T for x in z];order={x:j for j,x in enumerate(sorted(mods))};S=sum(u)
  for t in range(L):
   dest=r+g*(L*u[t]+order[mods[t]]-S);out[dest%q]=z[t]-q*(dest//q)
   for j in range(t+1,L):W+=abs(u[j]-u[t]-(mods[j]<mods[t]))
 return norm(out),W

def initial(K):
 q=1<<K;out=Counter()
 for E in product(*(range(1<<max(0,K-j-1)) for j in range(K))):out[norm(o.raw_from_coeff(K,0,[(1<<j)*(2*E[j]+1) for j in range(K)]))]+=1
 return out

def solve(K):
 q=1<<K;law=initial(K);total=sum(law.values());cache={};cost=0;word=[];rows=[]
 def apply(law,g):
  nxt=Counter();W=0
  for v,n in law.items():
   if (v,g) not in cache:cache[v,g]=fast(v,g)
   out,w=cache[v,g];nxt[out]+=n;W+=w*n
  return nxt,W
 def finalcost(law):
  return sum(n*apply(Counter({v:1}),1)[1] for v,n in law.items())/(q*total)
 for step in range(2*K):
  current=finalcost(law);best=(current,None,None,0)
  for g in range(2,2*q):
   nxt,W=apply(law,g);score=1+W/(q*total)+finalcost(nxt)
   if score<best[0]-1e-10:best=(score,g,nxt,W)
  if best[1] is None:break
  _,g,nxt,W=best;word.append(g);cost+=1+W/(q*total)
  rows.append(dict(g=g,mean_moves_per_site=[W,q*total],post_direct1_mean=finalcost(nxt),states=len(nxt)))
  law=nxt
 word.append(1);last=finalcost(law);cost+=1+last
 return dict(K=K,q=q,original_source_count=total,word=word,normalized_W_plus_passes=cost,normalized_mean_moves=cost-len(word),steps=rows,cache_entries=len(cache))
def main():
 rows=[]
 for K in range(2,6):
  row=solve(K);rows.append(row);print(json.dumps(row),flush=True)
 Path('scratch-agent-oct27-joint-geometry-common-law-service-search-audit.json').write_text(json.dumps(dict(scope='Finite ONE-law, SAME complete word, exact periodic fees, no all-size rate inferred.',rows=rows),indent=2),encoding='utf-8')
if __name__=='__main__':main()
