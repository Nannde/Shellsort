"""Direct all-rank-edge dual candidate on complete actual smooth words.
Not a finite-graph oracle and not an asserted asymptotic certificate.
"""
from random import Random
from math import log
import numpy as np

def counts(z):
 q=len(z);a=np.zeros(q,dtype=np.int64);a[1:]=np.cumsum(1-z[1:]);assert z[0]==2+a[-1];return a

def word(q):
 cap=q*(q-1);values=[];p=1
 while p<cap:
  g=p
  while g<cap:
   if q<=g and g//q<g%q:values.append(g)
   g*=3
  p*=2
 def degree(g):
  a=b=0
  while g%2==0:g//=2;a+=1
  while g%3==0:g//=3;b+=1
  return a+2*b
 return sorted(values,key=lambda g:(degree(g),-g),reverse=True)
def trace(a,ww):
 q=len(a);ids=np.arange(q);positions=ids.copy();fee=np.zeros(q,dtype=np.int64)
 for g in ww:
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s)
  assert np.all(e+np.roll(e,-s)<=0)
  t3,s3=divmod(3*g,q);assert np.all(a-np.roll(a,s3)-t3-(ids<s3)<=0)
  u=np.maximum(0,e);L=e[positions]>=0;R=e[(positions+s)%q]>0
  assert not np.any(L&R)
  positions=(positions+s*(R.astype(np.int64)-L.astype(np.int64)))%q;fee+=L
  a=a-u+np.roll(u,-s)
 return fee

def price(z,fee,toll):
 q=len(z);ids=np.arange(q);score=np.rint(np.fft.ifft(np.fft.fft(z)*np.conj(np.fft.fft(toll))).real).astype(np.int64);H=int(max(score));best=None
 for r in np.where(z>0)[0]:
  d=(r-ids)%q;drift=int(np.max(score+toll[(d+1)%q]-toll[d]))-H
  value=int(fee[r])-drift
  if best is None or value>best[0]:best=(value,int(fee[r]),drift,int(r))
 return best

def run(q,trials=100):
 rng=Random(120301+q);ww=word(q);ids=np.arange(q);toll=-np.array([r.bit_count() for r in range(q)],dtype=np.int64);best=None
 for tr in range(trials):
  z=np.zeros(q,dtype=np.int64)
  if tr<min(q,16):z[(tr*q)//min(q,16)]=q+1
  elif tr<32:
   z[:q//2]=0;z[q//2:]=2;z[-1]+=1;z=np.roll(z,rng.randrange(q))
  else:
   support=rng.sample(range(q),rng.randint(1,min(q,20)))
   for _ in range(q+1):z[rng.choice(support)]+=1
  fee=trace(counts(z),ww);b=price(z,fee,toll)
  if best is None or b[0]>best['price']:best=dict(q=q,price=b[0],fee=b[1],drift=b[2],r=b[3],trial=tr,maxfee=int(max(fee[z>0])),overlog=b[0]/log(q),chips=z.tolist() if q<=64 else None)
 print(best,flush=True)
if __name__=='__main__':
 import sys
 for q in tuple(map(int,sys.argv[1:])) or [16,32,64,128,256,512,1024,2048,4096]:run(q,80)
