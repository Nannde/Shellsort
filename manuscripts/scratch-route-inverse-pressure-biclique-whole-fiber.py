"""Exact decorated whole-fiber table for the finite biclique Gray block.
This is discovery data, not an extrapolated fee theorem.
"""
from itertools import permutations
from collections import defaultdict
import json

def gray(n):
 if n==1:return [0]
 a=gray(n//2);return [2*x for x in a]+[2*x+1 for x in reversed(a)]
def edges(n,off=None,reverse=False):
 m=n//2;off=m-1 if off is None else off
 D=gray(n)
 if reverse:D=D[::-1]
 return [(i,m+j) for d in D for i in range(m) if 0<=(j:=i+d-off)<m]
def replay(p,E):
 p=list(p);w=0
 for i,j in E:
  if p[i]>p[j]:p[i],p[j]=p[j],p[i];w+=1
 return tuple(p),w
rows=[]
for n in (2,4,8):
 for off in (n//2-1,n//2):
  for rev in (False,True):
   E=edges(n,off,rev);Z=defaultdict(int);M=defaultdict(int);hist=defaultdict(int)
   for p in permutations(range(n)):
    y,w=replay(p,E);Z[y]+=2**w;M[y]=max(M[y],w);hist[w]+=1
   mx=max(Z.values());outs=[y for y in Z if Z[y]==mx]
   row=dict(n=n,offset=off,reverse=rev,inputs=sum(hist.values()),outputs=len(Z),max_moves=max(M.values()),max_decorated_fiber=mx,max_fiber_outputs=outs[:3],move_histogram=dict(sorted(hist.items())))
   rows.append(row);print(row,flush=True)
open('scratch-route-inverse-pressure-biclique-whole-fiber.json','w').write(json.dumps(rows,indent=2))
