"""Exact Karp maximum cycle mean for fixed consecutive sortedness constraints."""
from collections import deque
from fractions import Fraction
import json

def graph(k,p):
 states=[(0,)*k];ix={states[0]:0};edges=[];j=0
 while j<len(states):
  a=states[j]
  for r in range(k):
   b=list(a);b[r]+=1
   if any(b[(t+p)%k]>b[t]+(t+p)//k for t in range(k)):continue
   v=min(b);b=tuple(x-v for x in b)
   if b not in ix:ix[b]=len(states);states.append(b)
   w=sum(max(0,a[t]-a[r]-(t<r)) for t in range(k) if t!=r)
   edges.append((j,ix[b],w))
  j+=1
 return states,edges

def mean(k,p):
 st,edges=graph(k,p);n=len(st);neg=-10**12;dp=[[0]*n]
 for t in range(n):
  b=[neg]*n
  for u,v,w in edges:
   b[v]=max(b[v],dp[-1][u]+w)
  dp.append(b)
 best=max(min(Fraction(dp[n][v]-dp[t][v],n-t) for t in range(n)) for v in range(n))
 return dict(k=k,p=p,states=n,edges=len(edges),mean=str(best))
if __name__=='__main__':
 for k in range(2,7):print(json.dumps(mean(k,k+1)),flush=True)
