from itertools import permutations

def states(N,m):
 for x in permutations(range(N)):
  if all(all(x[i]<x[i+m] for i in range(N-m) if i%m==r) for r in range(m)):yield x

def score(i,j,a,b,q):return min(1,max(0,(i-a)/q))+min(1,max(0,(b-j)/q))
for N,m,q in [(6,3,2),(8,4,3),(8,4,2),(9,3,2),(10,5,3),(10,4,3)]:
 found=0
 for x in states(N,m):
  z=list(x)
  for st in range(q):
   for pos in range(st+q,N,q):
    j=pos
    while j>=st+q and z[j-q]>z[j]:
     i=j-q;a,b=z[i],z[j]
     # evaluate threshold square drops for all ell between b+1..a
     before=[];after=[];zz=z.copy();zz[i],zz[j]=zz[j],zz[i]
     for ell in range(b+1,a+1):
      cb=[sum(v<ell for v in z[r::m]) for r in range(m)]
      ca=[sum(v<ell for v in zz[r::m]) for r in range(m)]
      before.append(sum(v*v for v in cb));after.append(sum(v*v for v in ca))
     if score(i,j,a,b,q)>0 and before==after:
      print('found FAR flat',N,m,q,'x',x,'state',tuple(z),'swap',i,j,a,b,'score',score(i,j,a,b,q),'E',before)
      found=1;break
     z[i],z[j]=z[j],z[i];j-=q
    if found:break
   if found:break
  if found:break
 print('case',N,m,q,'found?',found)
