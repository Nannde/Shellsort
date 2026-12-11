"""One global reflected-residue sweep of least fundamental acquisitions.

Optional stopping is a proved semigroup postcondition at runtime, not an
asymptotic guarantee. Every noninert selected pass has retained2g3g.
"""
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('R','scratch-route-global-word-continuation-residue-acquire.py');R=module_from_spec(s);s.loader.exec_module(R)

def build(q,stop=None,b=1,order=None):
 w=[r*(b*q+1)for r in range(q)];word=[];trace=[];skipped=[]
 for r in (R.G.reflected_indices(q)if order is None else order):
  c=max(w)-q+1
  if stop is not None and c<=stop:break
  choices=dict(R.candidates(q,w))
  if r not in choices:skipped.append(r);continue
  g=choices[r];assert g<w[r] and 2*g>=w[2*g%q] and 3*g>=w[3*g%q]
  w=[min(w[k],g+w[(k-g)%q])for k in range(q)];word.append(g);trace.append((r,g,c,max(w)-q+1))
 return dict(q=q,word=tuple(word),conductor=max(w)-q+1,trace=tuple(trace),skipped=tuple(skipped),apery=tuple(w))

if __name__=='__main__':
 for q in(8,16,32,64,128,256,512,1024,2048):
  d=build(q);print(dict(q=q,passes=len(d['word']),endconductor=d['conductor'],ratio=d['conductor']/q,skipped=len(d['skipped'])),flush=True)
