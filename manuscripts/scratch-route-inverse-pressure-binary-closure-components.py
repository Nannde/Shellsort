"""Fresh binary true-pass closure-component theorem indexing check.
No old verifier or numerical-periodic average is used.
"""
from itertools import combinations
import json

def held(B,N,h):return all(i in B or i+h not in B for i in range(max(0,N-h)))
def check(N,anchors,g,B):
 assert all(held(B,N,h)for h in anchors+(2*g,3*g))
 A=[i for i in range(N-g)if i not in B and i+g in B]
 sites=[j for i in A for j in (i,i+g)];assert len(sites)==len(set(sites))
 index={a:i for i,a in enumerate(A)};par=list(range(len(A)))
 def root(i):
  while par[i]!=i:par[i]=par[par[i]];i=par[i]
  return i
 for a,i in index.items():
  for R in anchors:
   if a+R in index:par[root(i)]=root(index[a+R])
 comps={}
 for i in range(len(A)):comps.setdefault(root(i),[]).append(i)
 masks=0
 for k in range(1<<len(A)):
  C=set(B)
  for j,a in enumerate(A):
   if k>>j&1:C.remove(a+g);C.add(a)
  legal=all(held(C,N,R)for R in anchors)
  union=all(len({(k>>j)&1 for j in ids})==1 for ids in comps.values())
  assert legal==union,(N,anchors,g,B,A,k,legal,union)
  masks+=1
 return int(bool(A)),masks,max(map(len,comps.values()),default=0)
rows=[]
for N in range(1,14):
 states=events=masks=biggest=0
 for q in range(1,min(N,5)+1):
  S=(q,q+1)
  for bits in range(1<<N):
   B={i for i in range(N)if bits>>i&1}
   if not all(held(B,N,R)for R in S):continue
   for g in range(1,N):
    if not all(held(B,N,h)for h in (2*g,3*g)):continue
    a,b,c=check(N,S,g,B);events+=a;masks+=b;biggest=max(biggest,c);states+=1
 row=dict(N=N,actual_passes=states,noninert=events,subsets=masks,max_forced_component=biggest)
 print(row,flush=True);rows.append(row)
open('scratch-route-inverse-pressure-binary-closure-components.json','w').write(json.dumps(rows,indent=2))
