from importlib.machinery import SourceFileLoader
M=SourceFileLoader('pf','scratch-joint-history-oct19-protected-ferrers.py').load_module()
from random import Random

def run(a,m):
 a=a[:];W=U=0
 for i,j in M.gates(m):
  if a[i]>a[j]:U+=a[i]==a[j]+1;W+=1;a[i],a[j]=a[j],a[i]
 return U,W
rng=Random(19)
for m in (8,16,32,64):
 word=M.gates(m);best=(0,0)
 for r in range(10):
  a=rng.sample(range(2*m),2*m);v=run(a,m)
  for t in range(12000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];q=run(a,m)
   if q>=v or rng.random()<.003:v=q
   else:a[i],a[j]=a[j],a[i]
   best=max(best,v)
 print(m,best,flush=True)
