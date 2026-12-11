"""Coherent checkpoint Hook LP discovery; numerical coefficients only.
Never a global certificate. All fees follow one fixed wholeword/ideal.
"""
from importlib.util import spec_from_file_location,module_from_spec
from functools import lru_cache
from math import log
from random import Random
import json
import numpy as np
from scipy.optimize import linprog

def load(name,path):
 s=spec_from_file_location(name,path);m=module_from_spec(s);s.loader.exec_module(m);return m
P=load('P','scratch-route-inverse-pressure-hook-samples.py')
@lru_cache(None)
def loghook(a):
 v=min(a);a=tuple(x-v for x in a)
 return log(P.H.from_counts(a)['hook'])
def eta(a,r):
 b=list(a);b[r]+=1
 return loghook(tuple(b))-loghook(tuple(a))
def field(a,r,B):
 q=len(a);a=list(a);p=r+q*a[r];f=0;ee=[eta(a,r)];ends={b for d,beg,b,K in B['phases']};sample=[0]
 for t,g in enumerate(B['word'],1):
  e=[a[s]-a[(s-g)%q]+(s-g)//q for s in range(q)];u=[max(x,0)for x in e];r=p%q
  L=e[r]>=0;R=e[(r+g)%q]>0;assert not(L and R)
  if L:f+=1;p-=g
  elif R:p+=g
  a=[a[s]-u[s]+u[(s+g)%q]for s in range(q)]
  assert p==(p%q)+q*a[p%q]
  if t in ends:ee.append(eta(a,p%q));sample.append(t)
 return f,ee,sample

def compositions(n,k,p=()):
 if k==1:yield p+(n,);return
 for j in range(n+1):yield from compositions(n-j,k-1,p+(j,))
def states(q,exact=False,trials=1000):
 if exact:
  return sorted({P.chips_to_counts(z)for z in compositions(q,q+1)})
 rng=Random(29183+q);out=set()
 for _ in range(trials):
  cuts=sorted(rng.sample(range(2*q),q));z=[];last=-1
  for c in cuts:z.append(c-last-1);last=c
  z.append(2*q-last-1)
  assert len(z)==q+1 and sum(z)==q
  out.add(P.chips_to_counts(z))
 return sorted(out)
def run(q,exact):
 B=P.W.build(q,q+1);aa=states(q,exact,trials=1000);rows=[];fees=[];witness=[];checkpoints=None
 rng=Random(q)
 for a in aa:
  rs=range(q)if exact else rng.sample(range(q),min(q,4))
  for r in rs:
   b=list(a);b[r]+=1
   if not all(b[(s+q+1)%q]<=b[s]+(s+q+1)//q for s in range(q)):continue
   f,e,cp=field(a,r,B)
   rows.append(e);fees.append(f);witness.append((a,r));checkpoints=cp
 X=np.asarray(rows);F=np.asarray(fees);results=[]
 for mode,cols in [('initial',[0]),('endpoints',[0,X.shape[1]-1]),('all_phase_checkpoints',list(range(X.shape[1])))]:
  XX=X[:,cols];res=linprog(np.r_[1.,np.zeros(len(cols))],A_ub=np.c_[-np.ones(len(F)),-XX],b_ub=-F,bounds=[(0,None)]+[(None,None)]*len(cols),method='highs')
  assert res.success,res.message
  residual=F-XX@res.x[1:];idx=int(np.argmax(residual));results.append(dict(mode=mode,price=float(res.x[0]),normalized_price=float(res.x[0])/log(q+1),columns=cols,coefficients=res.x[1:].tolist(),max_residual=float(max(residual)),witness_counts=witness[idx][0],witness_r=witness[idx][1],witness_fee=int(F[idx]),witness_etas=X[idx].tolist()))
 out=dict(q=q,scope='EXACT finite state set, numeric LP only'if exact else'RANDOM state subset, lower discovery only',states=len(aa),edges=len(F),passes=len(B['word']),checkpoints=checkpoints,results=results)
 print(out,flush=True);return out
if __name__=='__main__':
 import sys
 args=list(map(int,sys.argv[1:]or['4','8','16','32']))
 out=[run(q,q<=8)for q in args]
 open('scratch-route-inverse-pressure-checkpoint-hook-lp.json','w').write(json.dumps(out,indent=2))
