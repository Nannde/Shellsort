"""Fresh real matching cover-square check on finite binary ideals."""
from itertools import product
import json

def held(B,N,h):return all(i in B or i+h not in B for i in range(max(N-h,0)))
def active(B,N,g):return {i for i in range(N-g)if i not in B and i+g in B}
def run(B,N,g):
 A=active(B,N,g);assert len(A|{a+g for a in A})==2*len(A)
 return (B-{a+g for a in A})|A,A
rows=[]
for N in range(2,13):
 edges=left=right=still=0
 for q in range(1,min(N,5)+1):
  S=(q,q+1)
  for bits in range(1<<N):
   B={i for i in range(N)if bits>>i&1}
   if not all(held(B,N,h)for h in S):continue
   for p in range(N):
    if p in B:continue
    U=B|{p}
    if not all(held(U,N,h)for h in S):continue
    for g in range(1,N):
     if not all(held(C,N,h)for C in (B,U)for h in (2*g,3*g)):continue
     D,A=run(B,N,g);E,C=run(U,N,g);diff=E-D
     assert D<=E and len(diff)==1
     dest=next(iter(diff));edges+=1
     if dest==p-g:
      assert C==A|{p-g} and p-g not in A;left+=1
     elif dest==p+g:
      assert A==C|{p} and p not in C;right+=1
     else:assert dest==p and A==C;still+=1
 row=dict(N=N,rank_edges=edges,L=left,R=right,S=still)
 print(row,flush=True);rows.append(row)
open('scratch-route-inverse-pressure-cover-square.json','w').write(json.dumps(rows,indent=2))
