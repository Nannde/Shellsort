"""Acquire each target residue by its least currently fundamental gap.

Input-independent paid constructor; global residue priority persists
across conductor scales. No asymptotic fee bound is asserted.
"""
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('G','scratch-route-global-word-continuation-gray-word.py');G=module_from_spec(s);s.loader.exec_module(G)

def candidates(q,w):
 for r in range(1,q):
  lower=max((w[2*r%q]+1)//2,(w[3*r%q]+2)//3,r)
  g=r+q*max(0,(lower-r+q-1)//q)
  if g<w[r]:yield r,g

def build(q,exponent=1.35,mode='gray',policy='persist'):
 w=[r*(q+1)for r in range(q)];c=q*(q-1);word=[];trace=[]
 order=G.reflected_indices(q)if mode=='gray'else tuple(range(q-1,-1,-1))if mode=='desc'else tuple(range(q))
 pri={r:i for i,r in enumerate(order)};last=0
 while c>q**exponent:
  cs=list(candidates(q,w))
  if policy=='cycle':r,g=min(cs,key=lambda v:((pri[v[0]]-last)%q,v[1]));last=(pri[r]+1)%q
  else:r,g=min(cs,key=lambda v:(pri[v[0]],v[1]))
  before=c;w=[min(w[k],g+w[(k-g)%q])for k in range(q)];c=max(w)-q+1
  word.append(g);trace.append((g,before,c))
 positions=[pri[g%q]for g in word]
 rounds=bool(word)+sum(x<y for x,y in zip(positions[1:],positions))
 return dict(q=q,word=tuple(word),conductor=c,trace=tuple(trace),priority_rounds=rounds)

if __name__=='__main__':
 for q in(16,32,64,128,256,512,1024):
  for policy in('persist','cycle'):
   d=build(q,policy=policy);print(dict(q=q,policy=policy,passes=len(d['word']),conductor=d['conductor'],rounds=d['priority_rounds'],word=d['word']if q<=32 else None),flush=True)
