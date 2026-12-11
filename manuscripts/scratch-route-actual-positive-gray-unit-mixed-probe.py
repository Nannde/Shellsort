from importlib.machinery import SourceFileLoader
from random import Random
from math import log
M=SourceFileLoader('tb','scratch-route-global-positive-two-bank.py').load_module()
def gates(m):
 d=4*m;R=d+1
 gs=[g for g in M.build(d,R)['word'] if R<g<R+4*m and g%2]
 out=[]
 for g in gs:
  z=(g-R)//2-m
  out += [(i,m+i+z) for i in range(m) if 0<=i+z<m]
 assert len(out)==m*m
 return out

def run(v,es):
 a=v[:];u=w=0
 for i,j in es:
  if a[i]>a[j]:
   u+=a[i]==a[j]+1;w+=1;a[i],a[j]=a[j],a[i]
 return u,w
rng=Random(271018)
for m in [4,8,16,32]:
 es=gates(m);a=list(range(2*m));best=(0,0);bestv=None
 for restart in range(12):
  rng.shuffle(a);now=run(a,es)
  for step in range(3000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i]
   val=run(a,es)
   if val[0]>=now[0] or rng.random()<.002:now=val
   else:a[i],a[j]=a[j],a[i]
   if now>best:best=now;bestv=a[:]
 print(dict(m=m,maxunit=best[0],othermoves=best[1]-best[0],harmonic=m*sum(1/i for i in range(1,m+1)),source=bestv),flush=True)
