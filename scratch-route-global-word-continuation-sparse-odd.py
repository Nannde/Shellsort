"""Sparse paid odd acquisitions per true recursive even node.

At most k log2 d passes, each genuinely fundamental. Only a sufficiently
small proved conductor exponent would make this a completed improvement.
"""
from functools import lru_cache
from importlib.util import spec_from_file_location,module_from_spec
from math import log
s=spec_from_file_location('R','scratch-route-global-word-continuation-residue-acquire.py');R=module_from_spec(s);s.loader.exec_module(R)

@lru_cache(None)
def build(d,b=1,k=2,mode='conductor'):
 if d==1:return dict(word=(),c=0,w=(0,))
 RR=b*d+1;w=[r*RR for r in range(d)];word=[]
 if d>2:
  child=build(d//2,2*b,k,mode)
  for h in child['word']:
   g=2*h
   if g>=w[g%d]:continue
   assert 2*g>=w[2*g%d] and 3*g>=w[3*g%d]
   w=[min(w[r],g+w[(r-g)%d])for r in range(d)];word.append(g)
 for _ in range(k):
  choices=[]
  for r,g in R.candidates(d,w):
   if not r%2:continue
   new=[min(w[t],g+w[(t-r)%d])for t in range(d)]
   score=(max(new),sum(new))if mode=='conductor'else(sum(new),max(new))
   choices.append((score,g,new))
  if not choices:break
  score,g,w=min(choices);word.append(g)
 return dict(word=tuple(word),c=max(w)-d+1,w=tuple(w))

if __name__=='__main__':
 for d in(16,32,64,128,256,512,1024,2048):
  for k in(1,2,3,4):
   z=build(d,1,k);print(dict(q=d,k=k,passes=len(z['word']),c=z['c'],exponent=round(log(max(1,z['c']))/log(d),6)),flush=True)
