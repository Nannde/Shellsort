from importlib.machinery import SourceFileLoader
M=SourceFileLoader('protected','scratch-joint-history-oct19-protected-ferrers.py').load_module()
from random import Random
from math import log

def branch(a,word,m):
 a=a[:];unit=[];dirty=set();E=[]
 for i,j in word:
  if a[i]>a[j]:
   if a[i]==a[j]+1 and i not in dirty and j not in dirty:unit.append((i,j))
   elif a[i]>a[j]+1:dirty.update((i,j))
   a[i],a[j]=a[j],a[i]
 return len(unit)
rng=Random(19)
for m in (8,16,32,64):
 w=M.gates(m);best=0
 for r in range(5):
  a=rng.sample(range(2*m),2*m);v=branch(a,w,m)
  for t in range(5000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];q=branch(a,w,m)
   if q>=v or rng.random()<.003:v=q
   else:a[i],a[j]=a[j],a[i]
   best=max(best,v)
 print(m,best,m*sum(1/r for r in range(1,m+1)),flush=True)
