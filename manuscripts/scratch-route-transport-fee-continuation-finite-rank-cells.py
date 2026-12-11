"""Wholeword same-input dyadic numeric cell counts on finite ordinary arrays."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
import numpy as np
s=spec_from_file_location('S','scratch-route-entropy-fee-continuation-window-sweep.py');S=module_from_spec(s);s.loader.exec_module(S)
s=spec_from_file_location('F','scratch-route-global-word-continuation-long-period-bank.py');F=module_from_spec(s);s.loader.exec_module(F)

def run(q,n,trials=8):
 rng=Random(171133+q);word=S.build(q,q+1)['word'];ids=np.arange(n);best=None
 for tr in range(trials):
  if tr==0:v=F.finite_restriction([-(q-1)*r for r in range(q)],n)
  elif tr==1:v=F.finite_restriction(F.H.hard_source(q),n)
  elif tr==2:
   import json
   rows=json.loads(Path('scratch-route-transport-fee-continuation-window-isolation.json').read_text());hard=next((r['source']for r in rows if r['d']==q),None)
   v=F.finite_restriction(hard,n)if hard else F.source(q,n,rng,'reverse')
  else:v=F.source(q,n,rng,'reverse'if tr==3 else'random')
  levels={};cells={};phaselevels={};total=0
  for g in word:
   L=np.flatnonzero(v[:n-g]>v[g:])if g<n else np.empty(0,dtype=np.int64);R=L+g
   assert not(set(L.tolist())&set(R.tolist()))
   for i,j in zip(L,R):
    x,y=int(v[i]),int(v[j]);level=(x^y).bit_length();cell=y>>level
    levels[level]=levels.get(level,0)+1;cells[(level,cell)]=cells.get((level,cell),0)+1
    p=(g&-g).bit_length()-1;phaselevels[(p,level)]=phaselevels.get((p,level),0)+1
   old=v.copy();v[L]=old[R];v[R]=old[L];total+=len(L)
  density=max(levels.values(),default=0)/n
  # Cell normalizes by its ACTUAL rankinterval keycount, not by a cheapperiod.
  maxcell=max((cnt/(min(n,(cell+1)*2**level)-cell*2**level)for (level,cell),cnt in cells.items()),default=0)
  record=dict(q=q,N=n,trial=tr,totalrho=total/n,max_level_rho=density,max_cell_per_key=maxcell,levels=levels)
  if best is None or maxcell>best['max_cell_per_key']:best=record
 print(best,flush=True);return best
if __name__=='__main__':
 import json,sys
 rows=[run(q,128*q,10)for q in(tuple(map(int,sys.argv[1:]))or(32,64,128,256,512))]
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
