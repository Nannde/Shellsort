"""Recursive even acquisition with alternative current least-odd orders.

Conductor guarantee inherits Root's single-sweep induction. All phases
choose one genuine least fundamental gap per remaining odd residue.
No all-input successful-move estimate is asserted.
"""
from importlib.util import spec_from_file_location,module_from_spec
from functools import lru_cache
s=spec_from_file_location('R','scratch-route-global-word-continuation-residue-acquire.py');R=module_from_spec(s);s.loader.exec_module(R)

@lru_cache(None)
def build(d,b=1,mode='gray'):
 if d<2 or d&(d-1):raise ValueError('power-of-two d>=2')
 RR=b*d+1;w=[r*RR for r in range(d)];word=[]
 if d>2:
  child=build(d//2,2*b,mode)
  for g0 in child['word']:
   g=2*g0
   if g>=w[g%d]:continue
   assert 2*g>=w[2*g%d]and 3*g>=w[3*g%d]
   w=[min(w[r],g+w[(r-g)%d])for r in range(d)];word.append(g)
 start=len(word);remaining=set(range(1,d,2));priority={r:i for i,r in enumerate(R.G.reflected_indices(d))}
 while remaining:
  cs={r:g for r,g in R.candidates(d,w)if r in remaining}
  if not cs:break
  if mode=='descg':r=max(cs,key=lambda r:(cs[r],-priority[r]))
  elif mode=='ascg':r=min(cs,key=lambda r:(cs[r],priority[r]))
  elif mode=='ascres':r=min(cs)
  elif mode=='descres':r=max(cs)
  else:r=min(cs,key=lambda r:priority[r])
  g=cs[r];remaining.remove(r);w=[min(w[k],g+w[(k-g)%d])for k in range(d)];word.append(g)
 assert max(w)-d+1<=RR*(d.bit_length()-1)
 return dict(q=d,b=b,word=tuple(word),conductor=max(w)-d+1,odd_start=start)

if __name__=='__main__':
 s=spec_from_file_location('P','scratch-route-global-word-continuation-residue-acquire-profile.py');P=module_from_spec(s);s.loader.exec_module(P)
 for d in(16,32,64,128,256,512,1024):
  for mode in('gray','descg','ascg','ascres','descres'):
   out=build(d,1,mode);v=[-(d-1)*r for r in range(d)]
   print(dict(q=d,mode=mode,passes=len(out['word']),c=out['conductor'],canonicalrho=P.fee(v,out['word'])/d),flush=True)
