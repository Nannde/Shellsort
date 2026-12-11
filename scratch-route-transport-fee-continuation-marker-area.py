"""Exact marked fee area under legal chip weights, no independent rank maxima."""
from pathlib import Path
import importlib.util
from random import Random
import numpy as np
mods=[]
for name in ['smooth-directed','degree-directed','degree3-directed']:
 s=importlib.util.spec_from_file_location(name,Path(__file__).with_name('scratch-route-transport-fee-continuation-'+name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);mods.append((name,m))
for q in [64,128,256,512,1024,2048,4096,8192,16384,32768]:
 rng=Random(q);bests={name:None for name,m in mods}
 for tr in range(50):
  z=np.zeros(q,dtype=np.int64)
  if tr==0:z[q//2:]=2;z[-1]+=1
  elif tr==1:z[0]=q+1
  else:
   support=rng.sample(range(q),rng.randint(1,min(q,20)))
   for _ in range(q+1):z[rng.choice(support)]+=1
  for name,m in mods:
   f=m.trace(m.counts(z),m.word(q));weighted=float(z@f)/(q+1);rho=float(np.mean(f[z>0]));record=(weighted,rho,int(max(f[z>0])))
   if bests[name] is None or record[0]>bests[name][0]:bests[name]=record
 print(q,bests,flush=True)
