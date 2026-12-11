"""Exact one-pass actual affine matching inverse fiber, not a relaxed path.
UNSAT means no nontrivial earlier same-period preimage; timeout isUNKNOWN.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json,numpy as np,z3
s=spec_from_file_location('P',Path(__file__).with_name('scratch-route-transport-fee-continuation-window-prefix-fiber.py'));P=module_from_spec(s);s.loader.exec_module(P)

def inverse(output,g,prior,timeout=10000):
 q=len(output);bits=[z3.Bool('b'+str(r))for r in range(q)];solver=z3.Solver();solver.set(timeout=timeout)
 def old(i):return int(output[i%q]+q*(i//q))
 xx=[]
 for r in range(q):
  solver.add(z3.Or(z3.Not(bits[r]),z3.Not(bits[(r-g)%q])))
  if not old(r)<old(r+g):solver.add(z3.Not(bits[r]))
  xx.append(z3.If(bits[r],old(r+g),z3.If(bits[(r-g)%q],old(r-g),old(r))))
 for h in prior:
  for r in range(q):solver.add(xx[r]<xx[(r+h)%q]+q*((r+h)//q))
 solver.add(z3.Or(bits));status=solver.check()
 if status==z3.unsat:return dict(status='UNSAT',q=q,g=g)
 if status==z3.unknown:return dict(status='UNKNOWN',q=q,g=g,reason=solver.reason_unknown())
 model=solver.model();x=np.array([model.eval(v).as_long()for v in xx],dtype=np.int64);y,fee=P.replay(x.copy(),[g]);assert np.array_equal(y,output)and fee>0
 assert all(P.held(x,h)for h in prior)
 return dict(status='SAT',q=q,g=g,fee=fee,preimage=x.tolist())

if __name__=='__main__':
 import sys
 source=json.loads(Path('scratch-route-transport-fee-continuation-window-isolation.json').read_text());rows=[]
 for q in(tuple(map(int,sys.argv[1:]))or(32,64,128,256)):
  item=next(r for r in source if r['d']==q);y=np.array(item['source'],dtype=np.int64);prefix=[g for g in P.W.build(q,q+1)['word']if not g%2];counts={}
  for t in range(len(prefix)-1,-1,-1):
   prior=sorted(set([q,q+1]+prefix[:t]));row=inverse(y,prefix[t],prior);rows.append(row);counts[row['status']]=counts.get(row['status'],0)+1
   if row['status']!='UNSAT':print(dict(q=q,at=t,**row),flush=True);break
  print(dict(q=q,passes=len(prefix),exact_status_counts=counts),flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
