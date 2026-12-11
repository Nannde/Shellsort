"""Actual numerical dyadic-rank cell payment over one whole window sweep.
Assign each successful ordinary swap to its unique binary rank LCA cell.
No rankspan surrogate replaces moves, and no per-phase source reset.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
import numpy as np
s=spec_from_file_location('B',Path(__file__).with_name('scratch-route-transport-fee-continuation-window-scaled-bank.py'));B=module_from_spec(s);s.loader.exec_module(B)

def run(q,trials=30):
 rng=Random(171619+q);ids=np.arange(q);ww=B.S.build(q)['word'];best=None
 for tr in range(trials):
  z=np.zeros(q,dtype=np.int64)
  if tr==0:z[0]=q+1
  elif tr==1:z[q//2:]=2;z[-1]+=1
  else:
   support=rng.sample(range(q),rng.randint(1,min(q,20)))
   for _ in range(q+1):z[rng.choice(support)]+=1
  v=B.shadow(z,rng);cells={};levels={};events=[];fee=0
  for g in ww:
   t=(ids+g)//q;ss=(ids+g)%q;mask=v>v[ss]+q*t;L=ids[mask];R=ss[mask];old=v.copy()
   for r,s,tt in zip(L,R,t[mask]):
    high=int(old[r]);low=int(old[s]+q*tt);assert high>low
    # Translate both ranks simultaneously by multiple q to low in[0,q),
    # then assign a canonical dyadic interval in the nonnegative rank line.
    shift=(low//q)*q;lo=low-shift;hi=high-shift;level=(lo^hi).bit_length();cell=lo>>level
    levels[level]=levels.get(level,0)+1;cells[(level,cell)]=cells.get((level,cell),0)+1
    events.append((g,level,cell,lo,hi))
   v[L]=old[R]+q*t[mask];v[R]=old[L]-q*t[mask];fee+=len(L)
  # level0 never receives an unequal swap. At level<=logq many translated
  # cells contribute; normalize by their total fundamental rank mass q.
  maxlevel=max(levels.values(),default=0)/q
  if best is None or maxlevel>best['max_level_rho']:best=dict(q=q,trial=tr,totalrho=fee/q,max_level_rho=maxlevel,levels=levels,events=events if q<=64 else None)
 print(best,flush=True);return best
if __name__=='__main__':
 import json,sys
 rows=[run(q,20)for q in(tuple(map(int,sys.argv[1:]))or(64,128,256,512,1024,2048,4096))]
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
