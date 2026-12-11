"""Separate strict-underload and zero-underload true marker action."""
import importlib.util
from pathlib import Path
from random import Random
import numpy as np
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-transport-fee-continuation-smooth-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def run(q,trials=40):
 rng=Random(3387+q);best=None
 for tr in range(trials):
  z=np.zeros(q,dtype=np.int64)
  if tr==0:z[0]=q+1
  elif tr==1:z[q//2:]=2;z[-1]+=1
  else:
   for _ in range(q+1):z[rng.randrange(q)]+=1
  a=m.counts(z);ids=np.arange(q);r=ids.copy();strict=np.zeros(q,dtype=np.int64);tie=strict.copy();right=strict.copy()
  for g in m.word(q):
   t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0);S=e[r]>0;T=e[r]==0;R=e[(r+s)%q]>0;strict+=S;tie+=T;right+=R
   r=(r+s*(R.astype(np.int64)-(S|T).astype(np.int64)))%q;a=a-u+np.roll(u,-s)
  val=int(max((strict+tie)[z>0]));rr=int(np.argmax(np.where(z>0,strict+tie,-1)))
  if best is None or val>best['total']:best=dict(q=q,total=val,strict=int(strict[rr]),tie=int(tie[rr]),right=int(right[rr]),r=rr,trial=tr)
 print(best,flush=True)
if __name__=='__main__':
 for q in [16,32,64,128,256,512,1024,2048,4096,8192,16384,32768]:run(q,30)
