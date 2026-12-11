from itertools import permutations
from random import Random

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
def run(a,m):
 a=a[:];W=0;mx=0
 for g in gray(m):
  c=(g+1)%m
  for i in range(m):
   j=m+(i+c)%m
   if a[i]>a[j]:mx=max(mx,a[i]-a[j]);a[i],a[j]=a[j],a[i];W+=1
 return W,mx
rng=Random(19)
for m in (2,4,8,16):
 best=(0,0);src=None
 for r in range(8):
  a=rng.sample(range(2*m),2*m);W,M=run(a,m);v=W-5*max(0,M-2)
  for t in range(6000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];w,mx=run(a,m);q=w-5*max(0,mx-2)
   if q>=v or rng.random()<.002:v=q;W=w;M=mx
   else:a[i],a[j]=a[j],a[i]
   if M<=2 and W>best[0]:best=W,M;src=a[:]
 print(m,best,src,flush=True)
