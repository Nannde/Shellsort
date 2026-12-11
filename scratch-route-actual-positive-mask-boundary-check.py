"""Fresh direct ordinary tests of the multi-anchor actual-mask boundary."""
from itertools import permutations
from random import Random

def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))

def sortgap(x,g):
 y=list(x);w=0
 for i in range(g,len(x)):
  a=y[i];j=i
  while j>=g and y[j-g]>a:y[j]=y[j-g];j-=g;w+=1
  y[j]=a
 return y,w

def check(x,g):
 n=len(x)
 if not(held(x,2*g)and held(x,3*g)):return 0
 y,w=sortgap(x,g);bits=[int(x[i]>x[i+g])for i in range(n-g)]
 assert w==sum(bits)
 for a in range(1,g):
  if held(x,g-a)and held(x,g+a):
   assert not any(bits[i]and bits[i+a]for i in range(max(0,len(bits)-a)))
 for i,b in enumerate(bits):
  if b:assert y[i]==x[i+g]and y[i+g]==x[i]
 def bit(i):return bits[i]if 0<=i<len(bits)else 0
 anchors=0;defects=0;spanclock=0;excessclock=0
 for R in range(1,g):
  if not held(x,R):continue
  anchors+=1;h=g-R;D=0;transitions=0;runs=0
  for k in range(n-h):
   d=int(y[k]>y[k+h]);t=abs(bit(k)-bit(k-R));D+=d;transitions+=t
   assert t<=d,(x,g,R,y,bits,k)
  for k in range(n-g):runs+=int(bit(k)and not bit(k-R))
  assert transitions==2*runs and 2*runs<=D
  defects+=D
  spanclock+=sum(max(0,y[k]-y[k+h])for k in range(n-h))
  excessclock+=sum(max(0,y[k]-y[k+h]-1)for k in range(n-h))
 spans=[x[i]-x[i+g]for i,b in enumerate(bits)if b]
 assert sum(max(0,2*anchors-delta+1)for delta in spans)<=2*defects
 assert 2*anchors*w<=sum(delta-1 for delta in spans)+2*defects
 ms=[max(0,2*anchors-delta+1)for delta in spans]
 assert sum((m+1)**2//4 for m in ms)<=2*spanclock
 assert sum((m-1)**2//4 if m else 0 for m in ms)<=2*excessclock
 for q in range(1,g-1):
  if not(held(x,q)and held(x,q+1)):continue
  t,s=divmod(g,q)
  Dq=sum(y[k]>y[k+g-q]for k in range(n-g+q))
  DR=sum(y[k]>y[k+g-q-1]for k in range(n-g+q+1))
  assert 2*w<=abs(t-s)*Dq+s*DR
 return anchors

if __name__=='__main__':
 histories=anchors=0
 for n in range(2,9):
  for x in permutations(range(n)):
   for g in range(2,n):anchors+=check(x,g);histories+=1
 rng=Random(867551)
 for n in (12,20,40,80):
  for _ in range(200):
   x=rng.sample(range(n),n)
   for R in rng.sample(range(2,n),min(5,n-2)):
    x,_=sortgap(x,R)
   for g in range(2,n):anchors+=check(x,g);histories+=1
 print(dict(histories=histories,retained_anchor_instances=anchors,status='pass'))
