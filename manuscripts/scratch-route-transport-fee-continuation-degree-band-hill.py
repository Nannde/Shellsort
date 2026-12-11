"""Adversarial wholeword marked-edge search; finite exploration only."""
from pathlib import Path
import importlib.util
import numpy as np
from random import Random
from math import exp,log
s=importlib.util.spec_from_file_location('smooth',Path(__file__).with_name('scratch-route-transport-fee-continuation-degree-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

def hill(q,steps=1500,restarts=3):
 rng=Random(q+251017);ww=m.word(q);best=None
 def evaluate(z):
  a=m.counts(z);ids=np.arange(q);positions=ids.copy();cost={}
  for g in ww:
   t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(0,e);L=e[positions]>=0;R=e[(positions+s)%q]>0
   positions=(positions+s*(R.astype(np.int64)-L.astype(np.int64)))%q;a=a-u+np.roll(u,-s)
   temp=g;aa=bb=0
   while temp%2==0:temp//=2;aa+=1
   while temp%3==0:temp//=3;bb+=1
   band=aa+2*bb
   if band not in cost:cost[band]=np.zeros(q,dtype=np.int64)
   cost[band]+=L
  fee=np.max(np.array(list(cost.values())),axis=0)
  r=int(np.argmax(np.where(z>0,fee,-10**9)));return int(fee[r]),r
 for restart in range(restarts):
  z=np.ones(q,dtype=np.int64)
  if restart==0:z[:q//2]=0;z[q//2:]=2
  elif restart==1:z[:]=0;z[0]=q
  else:
   z[:]=0;support=rng.sample(range(q),min(q,12))
   for _ in range(q):z[rng.choice(support)]+=1
  z[rng.randrange(q)]+=1;f,r=evaluate(z)
  for it in range(steps):
   source=rng.choice(np.flatnonzero(z));target=rng.randrange(q)
   if source==target:continue
   amount=1 if rng.random()<.8 else rng.randrange(1,int(z[source])+1)
   zz=z.copy();zz[source]-=amount;zz[target]+=amount
   ff,rr=evaluate(zz);temp=max(.05,.8*(1-it/steps))
   if ff>=f or rng.random()<exp((ff-f)/temp):z=zz;f=ff;r=rr
   if best is None or f>best['fee']:
    best=dict(q=q,fee=f,r=r,restart=restart,step=it,overlog2=f/log(q,2),chips=z.tolist())
 print({k:v for k,v in best.items() if k!='chips'},flush=True)
 return best
if __name__=='__main__':
 import sys,json
 qs=tuple(map(int,sys.argv[1:])) or (64,128,256,512,1024)
 rows=[hill(q,600,2) for q in qs]
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
