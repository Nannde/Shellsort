"""Exact nonlinear derivative of same smooth trajectory for a chip rank edge.
Potential candidate is the sum of smoothing distances along the whole word.
"""
from pathlib import Path
import importlib.util,numpy as np
from random import Random
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-transport-fee-continuation-smooth-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def trace(z):
 a=m.counts(z);q=len(z);ids=np.arange(q);r=ids.copy();Lfees=np.zeros(q,dtype=np.int64);Rfees=Lfees.copy();binary=[]
 for g in m.word(q):
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0);L=e[r]>=0;R=e[(r+s)%q]>0;Lfees+=L;Rfees+=R;r=(r+s*(R.astype(np.int64)-L.astype(np.int64)))%q;a=a-u+np.roll(u,-s);binary.append(int(sum(u)))
 return Lfees,Rfees,binary
for q in [64,128,256,512,1024,4096]:
 rng=Random(q);best=None
 for tr in range(40):
  z=np.zeros(q,dtype=np.int64)
  if tr==0:z[q//2:]=2;z[-1]+=1
  else:
   support=rng.sample(range(q),rng.randint(1,min(q,12)))
   for _ in range(q+1):z[rng.choice(support)]+=1
  L,R,bb=trace(z);variation=L+R;net=L-R;rr=int(np.argmax(np.where(z>0,variation,-1)))
  row=(int(variation[rr]),int(net[rr]),int(L[rr]),int(R[rr]))
  if best is None or row[0]>best[0]:best=row
 print(q,best,flush=True)
