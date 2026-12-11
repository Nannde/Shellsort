"""Real finite rank-window embedding; no writes or frozen mutations."""
from math import isqrt

def embed_window(graph,edge_indices):
 if graph.get("status")!="exact" or not edge_indices:raise ValueError("exact graph and nonempty path required")
 edges=graph["edges"];q=graph["q"];H=graph["heightBound"]
 u=edges[edge_indices[0]][0];counts=list(graph["states"][u])
 positions=sorted(r+q*j for r in range(q) for j in range(counts[r]));prefix=len(positions);fee=0
 for k in edge_indices:
  a,v,r,w=edges[k]
  if a!=u:raise ValueError("not a path")
  positions.append(r+q*counts[r]);counts[r]+=1;fee+=w;u=v
 M=max(counts);seen=set(positions)
 positions.extend(i for i in range(q*M) if i not in seen)
 x=[0]*len(positions)
 for rank,p in enumerate(positions):x[p]=rank
 assert len(x)<=len(edge_indices)+2*q*H
 assert all(x[i]<x[i+g] for g in graph["generators"] for i in range(len(x)-g))
 return dict(input=tuple(x),window_fee=fee,prefix=prefix,suffix=len(x)-prefix-len(edge_indices),padding=len(x)-len(edge_indices))

def source_parameters(n):
 if type(n)is not int or n<16:raise ValueError("seed n>=16 required")
 q=max(2,isqrt(n)//max(2,n.bit_length()))
 while 2*q*q>=n:q-=1
 if q<2:raise ValueError("source too small")
 return dict(q=q,height=q,padding=2*q*q,denominator=n-2*q*q)

def transferred_price(n,D,q=None):
 if q is None:q=source_parameters(n)["q"]
 if q<2 or 2*q*q>=n:raise ValueError("need 2q^2<n")
 return D/(n-2*q*q)
