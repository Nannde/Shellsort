"""Independent new conditional-scale atom and signed-lifetime checks."""
from pathlib import Path
import importlib.util
from random import Random
from math import log
import numpy as np
s=importlib.util.spec_from_file_location('banks',Path(__file__).with_name('scratch-route-transport-fee-continuation-integrated.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def atoms(w):
 q=len(w);M=q+1;b=m.banks(w);E=[q*b[(1<<j)-1]-M*log((1<<j)*M/q) for j in range(q.bit_length()-1)]+[0.0]
 C=np.array(E[:-1])-np.array(E[1:]);assert min(C)>-1e-8
 assert max(C)<M*log(2)+1e-8
 return C
rng=Random(17410217);histories=passes=signed=0;max_ratio=0
for q in [4,8,16,32,64]:
 values=set();a=1
 while a<q*q:
  b=a
  while b<q*q:
   if b>=q:values.add(b)
   b*=3
  a*=2
 word=sorted(values,reverse=True)
 for trial in range(10):
  z=[0]*q;support=rng.sample(range(q),rng.randint(1,min(q,10)))
  for _ in range(q):z[rng.choice(support)]+=1
  w=m.B.from_chips(z,rng);C0=atoms(w);C=C0.copy();rows=[];bill=0.0
  for g in word:
   assert all(m.B.at(w,i)<m.B.at(w,i+k*g) for k in [2,3] for i in range(q))
   out,W=m.B.passed(w,g);Cp=atoms(out)
   assert all(sum(Cp[j:])<=sum(C[j:])+1e-7 for j in range(len(C)))
   price=np.array([rng.randrange(8)/3 for _ in C]);bill+=float(price@(C-Cp));rows.append(price)
   w=out;C=Cp;passes+=1
  arr=np.array(rows);b=np.maximum(0,np.diff(arr,axis=1)).max(axis=0);env=np.cumsum(np.concatenate(([arr[:,0].max()],b)))
  bank=float(env@C0);assert bill<=bank+1e-7
  histories+=1;signed+=1
print(dict(histories=histories,actual_complete_passes=passes,signed_temporal_price_histories=signed,scope='new finite implementation checks; all-size proofs are analytic'))
