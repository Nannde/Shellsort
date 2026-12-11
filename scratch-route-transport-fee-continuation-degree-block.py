"""Block-row reduction probe for the true marked lower-set dynamics."""
import importlib.util
from pathlib import Path
from random import Random
import numpy as np
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-transport-fee-continuation-degree-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def run(q,trials=50):
 rng=Random(771+q);ww=m.word(q);best=None
 for tr in range(trials):
  z=np.zeros(q,dtype=np.int64)
  if tr<2:z[q//2:]=2;z[-1]+=1
  else:
   support=rng.sample(range(q),rng.randint(1,min(q,16)))
   for _ in range(q+1):z[rng.choice(support)]+=1
  a=m.counts(z);ids=np.arange(q);r=ids.copy();fee=np.zeros(q,dtype=np.int64);cost={};fromq=q.bit_length()-1
  for g in ww:
   t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0)
   L=e[r]>=0;R=e[(r+s)%q]>0;r=(r+s*(R.astype(np.int64)-L.astype(np.int64)))%q;fee+=L;a=a-u+np.roll(u,-s)
   temp=g;aa=bb=0
   while temp%2==0:temp//=2;aa+=1
   while temp%3==0:temp//=3;bb+=1
   band=aa+2*bb
   if band not in cost:cost[band]=np.zeros(q,dtype=np.int64)
   cost[band]+=L
  legal=z>0
  for band,values in cost.items():
   val=int(max(values[legal]));rr=int(np.argmax(np.where(legal,values,-1)))
   if best is None or val>best['bandfee']:best=dict(q=q,bandfee=val,band=band,r=rr,totalfee=int(fee[rr]),trial=tr)
 print(best,flush=True)
if __name__=='__main__':
 for q in [64,128,256,512,1024,2048,4096,8192,16384]:run(q,30)
