from random import Random
from math import log2

def gray(n):
 if n==1:return [0]
 a=gray(n//2);return [2*x for x in a]+[2*x+1 for x in a[::-1]]
def es(m):return [(i,m+j) for d in gray(2*m) for i in range(m) if 0<=(j:=i+d-m+1)<m]
def run(a,word):
 a=a[:];w=0
 for i,j in word:
  if a[i]>a[j]:a[i],a[j]=a[j],a[i];w+=1
 return w
rng=Random(191026)
for m in (8,16,32):
 word=es(m);best=0;bp=None
 for rst in range(8):
  a=list(range(2*m));rng.shuffle(a);v=run(a,word)
  for t in range(8000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];q=run(a,word)
   if q>=v or rng.random()<0.002:v=q
   else:a[i],a[j]=a[j],a[i]
   if v>best:best=v;bp=a[:]
 print(m,best,best/(m*log2(m)),bp,flush=True)
