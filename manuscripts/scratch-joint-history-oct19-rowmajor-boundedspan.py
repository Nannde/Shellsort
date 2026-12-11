from random import Random

def run(a,m):
 a=a[:];W=0;mx=0
 for i in range(m):
  for j in range(m,2*m):
   if a[i]>a[j]:mx=max(mx,a[i]-a[j]);a[i],a[j]=a[j],a[i];W+=1
 return W,mx
rng=Random(19)
for m in (4,8,16,32):
 best=0;src=None
 for r in range(10):
  a=rng.sample(range(2*m),2*m);W,M=run(a,m);v=W-10*max(0,M-2)
  for t in range(10000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];w,mx=run(a,m);q=w-10*max(0,mx-2)
   if q>=v or rng.random()<.001:v=q;W=w;M=mx
   else:a[i],a[j]=a[j],a[i]
   if M<=2 and W>best:best=W;src=a[:]
 print(m,best,src,flush=True)
