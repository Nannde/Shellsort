from functools import lru_cache
from itertools import permutations
L=set(range(3));R=set(range(3,6));target={(i,j) for i in L for j in R if j-3!=i};edges=list(target);idx={e:k for k,e in enumerate(edges)};full=(1<<len(edges))-1
@lru_cache(None)
def solve(seq,mask):
 if mask==full:return ()
 for z,v in enumerate(seq):
  if all((mask>>idx[e])&1 for e in edges if v in e):
   a=solve(seq[:z]+seq[z+1:],mask)
   if a is not None:return (('delete',v),)+a
 for z in range(len(seq)-1):
  j,i=seq[z:z+2]
  if i in L and j in R and (i,j) in idx and not(mask>>idx[i,j]&1):
   a=solve(seq[:z]+(i,j)+seq[z+2:],mask|(1<<idx[i,j]))
   if a is not None:return (('swap',i,j),)+a
 return None
for seq in permutations(range(6)):
 a=solve(seq,0)
 if a is not None:print('realized',seq,a,flush=True);break
else:print('not realizable C6 in bubble-with-deletions',solve.cache_info(),flush=True)
