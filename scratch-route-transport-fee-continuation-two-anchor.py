"""All-length integrated spatial entropy: same actual periodic pass ratios."""
import importlib.util
from pathlib import Path
import numpy as np
from random import Random
s=importlib.util.spec_from_file_location('base',Path(__file__).with_name('scratch-route-transport-fee-continuation-multiscale.py'));B=importlib.util.module_from_spec(s);s.loader.exec_module(B)

def banks(w):
 q=len(w);values=np.array(w,dtype=np.int64)
 a=(np.arange(q)[:,None]-values[None,:]+q-1)//q
 z=1+np.roll(a,1,axis=1)-a;z[:,0]+=1
 assert np.min(z)>=0
 pref=np.concatenate((np.zeros((q,1),dtype=np.int64),np.cumsum(np.tile(z,(1,2)),axis=1)),axis=1)
 ans=[]
 for L in range(1,q):
  mass=pref[:,q:q+q]-pref[:,q-L:q+q-L]
  phi=np.where(mass>0,mass*np.log(np.maximum(mass,1)),0)
  ans.append(float(phi.sum())/(q*q*L))
 return np.array(ans)
def reverse(w):
 q=len(w)
 d=np.roll(np.array(w,dtype=np.int64),-1)-w+q
 d[-1]+=q
 assert min(d)>0
 return float(np.log((q+1)/d).sum()/q)
def run(q,trials=40):
 rng=Random(717413+q);best=None;count=0
 for tr in range(trials):
  z=[0]*q
  if tr<q//2:
   z=[0 if r<q//2 else 2 for r in range(q)]
   if q%2:z[-1]=1
  else:
   support=rng.sample(range(q),rng.randint(1,min(q,12)))
   for _ in range(q):z[rng.choice(support)]+=1
  w=B.from_chips(z,rng);before=banks(w)
  gaps=set([q,q+1,q*q//4+q//2,q*q//8+q//2,q*q//3])
  gaps.update(rng.randrange(q,max(q+1,q*q//2)) for _ in range(15))
  for g in gaps:
   if not all(B.at(w,i)<B.at(w,i+k*g) for k in (2,3) for i in range(q)):continue
   out,W=B.passed(w,g)
   if not W:continue
   losses=before-banks(out)
   loss=reverse(w)-reverse(out)+losses.sum()/q
   assert loss>=-1e-9
   ratio=(W/q)**2/max(loss,1e-15)
   count+=1
   if best is None or ratio>best['ratio']:
    best=dict(ratio=ratio,W=W,g=g,loss=loss,chips=z,input=w)
 print(dict(q=q,passes=count,best=best),flush=True)
if __name__=='__main__':
 import sys,json
 rows=[run(q,30) for q in (tuple(map(int,sys.argv[1:])) or (8,12,16,24,32,48,64,96,128))]
