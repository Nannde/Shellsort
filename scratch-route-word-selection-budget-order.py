"""Exact finite budget-order synthesis in the physical LOW quotient.
Successful results are literal all-marked-edge certificates, not asymptotics.
"""
from bisect import bisect_left

def parking(a):
 q=len(a);M=max(a);L=max(i for i,x in enumerate(a) if x==M)
 return q*M+L-sum(a)-q+1

def transitions(graph,g):
 import numpy as np
 q=graph["physical_modulus"];states=graph["states"];idx={a:u for u,a in enumerate(states)}
 edgeidx={(u,r):ei for ei,(u,v,r,f) in enumerate(graph["edges"])}
 dest=np.zeros(len(graph["edges"]),dtype=np.int64);fee=np.zeros(len(dest),dtype=np.int64)
 for u,a in enumerate(states):
  B=sorted(r+q*j for r in range(q) for j in range(a[r]));groups={}
  for p in B:groups.setdefault(p%g,[]).append(p)
  counts=[0]*q
  for s,positions in groups.items():
   for j in range(len(positions)):counts[(s+g*j)%q]+=1
  c=min(counts);b=tuple(x-c for x in counts);v=idx[b]
  assert sum(b)%q==0
  for r in range(q):
   if (u,r) not in edgeidx:continue
   ei=edgeidx[(u,r)];z=r+q*a[r];bucket=groups.get(z%g,())
   znew=z%g+g*len(bucket)
   dest[ei]=edgeidx[(v,znew%q)]
   fee[ei]=z//g-bisect_left(bucket,z)
 return dest,fee

def synthesize(graph,basis,price,*,max_nodes=100000):
 import numpy as np
 T={g:transitions(graph,g) for g in basis};hh=[parking(a) for a in graph["states"]]
 budget=np.array([price+hh[v]-hh[u] for u,v,r,f in graph["edges"]],dtype=np.int64)
 assert budget.min()>=0
 nodes=0
 def dfs(rem,cur,cost,word):
  nonlocal nodes
  nodes+=1
  if nodes>max_nodes:return None
  if not rem:return (word,cost)
  # Try a central pivot first but search all other orders when it fails.
  mid=len(rem)//2;order=rem[mid:mid+1]+rem[:mid]+rem[mid+1:]
  for g in order:
   d,f=T[g];nxt=cost+f[cur]
   if np.any(nxt>budget):continue
   ans=dfs(tuple(x for x in rem if x!=g),d[cur],nxt,word+(g,))
   if ans is not None:return ans
  return None
 E=len(graph["edges"]);ans=dfs(tuple(basis),np.arange(E),np.zeros(E,dtype=np.int64),())
 if ans is None:return dict(status="UNKNOWN" if nodes>max_nodes else "EXHAUSTED_THIS_PARKING_BUDGET",nodes=nodes)
 word,cost=ans
 assert np.all(cost<=budget)
 return dict(status="EXACT_ALL_MARKED_EDGE_BUDGET",word=word,price=price,nodes=nodes,maxmarker=int(cost.max()))
