from random import Random
from math import log

def run(m,src,word):
 a=src[:];W=Z=0
 for i,j in word:
  if a[i]>a[j]:
   W+=1;Z+=log(a[i]-a[j]);a[i],a[j]=a[j],a[i]
 return Z,W
rng=Random(19)
for m in (4,8,16,32):
 word=[(i,m+j) for i in range(m) for j in range(m)];best=(0,0)
 for restart in range(3):
  a=rng.sample(range(2*m),2*m);v=run(m,a,word)
  for t in range(5000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];b=run(m,a,word)
   if b>=v:v=b
   else:a[i],a[j]=a[j],a[i]
   best=max(best,v)
 print(m,best,best[0]/(m*log(m)),flush=True)
