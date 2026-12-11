from functools import lru_cache
def solve(N,S,g):
 pred=[0]*N
 for s in S:
  for i in range(N-s):pred[i+s]|=1<<i
 pairs=[(i,j) for i in range(N) for j in range(i+g,N,g)]
 @lru_cache(None)
 def f(mask):
  if mask==(1<<N)-1:return (0,())
  best=(-1,())
  for v in range(N):
   if not(mask>>v&1) and pred[v]&~mask==0:
    add=sum(1 for i,j in pairs if j==v and not(mask>>i&1))
    val,path=f(mask|1<<v)
    if add+val>best[0]:best=(add+val,(v,)+path)
  return best
 m,order=f(0)
 x=[0]*N
 for rank,pos in enumerate(order):x[pos]=rank
 return m,tuple(x),order
def holes(S,N):
 a=[False]*(N+1);a[0]=True
 for x in range(N+1):
  if a[x]:
   for s in S:
    if x+s<=N:a[x+s]=True
 return [h for h in range(1,N) if not a[h]]
for S in ((3,4),(3,4,5),(4,5),(4,5,6),(3,5,7)):
 for N in range(max(S)+1,16):
  m,x,o=solve(N,S,1);hs=holes(S,N);U=sum(N-h for h in hs)
  if 2*m<U:
   print('counter',S,N,'moves',m,'holes',hs,'U',U,'input',x,'order',o)
   raise SystemExit

