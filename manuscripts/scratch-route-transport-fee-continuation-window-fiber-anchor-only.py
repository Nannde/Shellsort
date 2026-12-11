"""Extract actual-order UNSAT cores for one same-output prefix fiber."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json,numpy as np,z3
s=spec_from_file_location('P',Path(__file__).with_name('scratch-route-transport-fee-continuation-window-prefix-fiber.py'));P=module_from_spec(s);s.loader.exec_module(P)

def core(output,g,prior):
 q=len(output);b=[z3.Bool('b'+str(r))for r in range(q)];solver=z3.Solver();solver.set(unsat_core=True,timeout=20000);labels={}
 def add(e,name,meta):solver.assert_and_track(e,name);labels[name]=meta
 def old(i):return int(output[i%q]+q*(i//q))
 x=[]
 for r in range(q):
  add(z3.Or(z3.Not(b[r]),z3.Not(b[(r-g)%q])),'matching_'+str(r),('matching',r))
  if not old(r)<old(r+g):add(z3.Not(b[r]),'ordered_'+str(r),('output_notordered',r))
  x.append(z3.If(b[r],old(r+g),z3.If(b[(r-g)%q],old(r-g),old(r))))
 for h in prior:
  for r in range(q):add(x[r]<x[(r+h)%q]+q*((r+h)//q),'held_'+str(h)+'_'+str(r),('held',h,r))
 add(z3.Or(b),'nontrivial',('nontrivial',));status=solver.check()
 if status!=z3.unsat:return dict(q=q,g=g,status=str(status))
 raw=[str(v)for v in solver.unsat_core()];needed={}
 for name in raw:
  t=labels[name]
  if t[0]=='held':needed[t[1]]=needed.get(t[1],0)+1
 return dict(q=q,g=g,status='UNSAT',core_size=len(raw),held_histogram=needed,core=[labels[name]for name in raw])
if __name__=='__main__':
 import sys
 q=int(sys.argv[1])if len(sys.argv)>1 else 64;item=next(r for r in json.loads(Path('scratch-route-transport-fee-continuation-window-isolation.json').read_text())if r['d']==q);y=np.array(item['source'],dtype=np.int64);prefix=[g for g in P.W.build(q,q+1)['word']if not g%2];rows=[]
 for t in [len(prefix)-1,len(prefix)//2,0]:
  r=core(y,prefix[t],[q,q+1]);rows.append(r);print({k:v for k,v in r.items()if k!='core'},flush=True)
 Path(__file__).with_name('scratch-route-transport-fee-continuation-window-fiber-anchor-only.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
