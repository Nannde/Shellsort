"""Wholeword coalescence of all genuinely legal marked rank edges."""
import importlib.util
from pathlib import Path
from random import Random
import numpy as np
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-transport-fee-continuation-smooth-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
for q in [64,128,256,512,1024,4096]:
 rng=Random(q);best=None
 for tr in range(20):
  z=np.zeros(q,dtype=np.int64)
  if tr==0:z[q//2:]=2;z[-1]+=1
  else:
   for _ in range(q+1):z[rng.randrange(q)]+=1
  a=m.counts(z);ids=np.arange(q);r=ids.copy();p=ids+q*a;active=z>0;fee=np.zeros(q,dtype=np.int64);no_merge=fee.copy()
  for g in m.word(q):
   t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0);L=e[r]>=0;R=e[(r+s)%q]>0
   oldp=p.copy();p+=g*(R.astype(np.int64)-L.astype(np.int64));r=(r+s*(R.astype(np.int64)-L.astype(np.int64)))%q;a=a-u+np.roll(u,-s);fee+=L
   for rr in np.where(active&L)[0]:
    if len(set(oldp[active & (p==p[rr])]))==1:no_merge[rr]+=1
  rr=int(np.argmax(np.where(active,no_merge,-1)));row=(int(no_merge[rr]),int(fee[rr]))
  if best is None or row[0]>best[0]:best=row
 print(q,best,flush=True)
