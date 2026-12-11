"""Pure-phase fixed-base true marker dynamics after actual prefix saturation."""
from pathlib import Path
import importlib.util
from random import Random
import numpy as np
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-transport-fee-continuation-degree-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def run(q,trials=30):
 rng=Random(q);ww=m.word(q);best=0
 for tr in range(trials):
  z=np.zeros(q,dtype=np.int64);support=rng.sample(range(q),rng.randint(1,min(q,12)))
  for _ in range(q+1):z[rng.choice(support)]+=1
  a=m.counts(z);ids=np.arange(q)
  for g in ww:
   t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0);a=a-u+np.roll(u,-s)
  fees=m.trace(a,ww);z=1+np.roll(a,1)-a;z[0]+=1
  best=max(best,int(max(fees[z>0])))
 print(q,best,flush=True)
if __name__=='__main__':
 for q in [64,128,256,512,1024,4096,16384,65536]:run(q)
