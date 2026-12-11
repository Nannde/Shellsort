from functools import lru_cache
from itertools import combinations
def max_ext(N,S,g):
 pred=[0]*N
 for s in S:
  for i in range(N-s):pred[i+s]|=1<<i
 pairs=[(i,j) for i in range(N) for j in range(i+g,N,g)]
 @lru_cache(None)
 def f(mask):
  if mask==(1<<N)-1:return 0
  z=-1
  for v in range(N):
   if not(mask>>v&1) and pred[v]&~mask==0:
    add=sum(i not in [] for i,j in pairs if j==v and not(mask>>i&1))
    z=max(z,add+f(mask|1<<v))
  return z
 return f(0)
def closure_holes(S,N):
 h=[]
 for d in range(1,N):
  ok=False
  # unbounded coin DP
  a=[False]*(d+1);a[0]=True
  for x in range(d+1):
   if a[x]:
    for s in S:
     if x+s<=d:a[x+s]=True
  if not a[d]:h.append(d)
 return h
sets=[(2,3),(2,5),(3,4),(3,4,5),(2,3,5),(4,5),(4,5,6),(3,5,7),(4,6,7),(4,7,9),(5,6,7)]
for S in sets:
 rows=[]
 for N in range(max(S)+1,13):
  m=max_ext(N,S,1);hs=closure_holes(S,N);U=sum(N-h for h in hs)
  rows.append((N,m,U,m*2-U))
 print(S,rows)

