"""Exact directed parent-minus-children internal-hook calibration."""
from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction
s=spec_from_file_location('H','scratch-route-global-word-continuation-fullary-hook.py');H=module_from_spec(s);s.loader.exec_module(H)
s=spec_from_file_location('C','scratch-route-global-word-continuation-helix-coarsening.py');C=module_from_spec(s);s.loader.exec_module(C)

def probe(d,b):
 low=None;high=None;count=0
 for z in H.compositions(b*d+1,d):
  t=H.tree(z,b);ev,od=C.children(z);child=[H.tree(ev,2*b),H.tree(od,2*b)]
  for r,k in enumerate(z):
   if not k:continue
   ratio=H.ratio(t,r)['ratio']/H.ratio(child[r%2],r//2)['ratio']
   entry=(ratio,z,r)
   if low is None or ratio<low[0]:low=entry
   if high is None or ratio>high[0]:high=entry
   count+=1
 print(dict(d=d,b=b,edges=count,min_K_ratio=str(low[0]),low_witness=low[1:],max_K_ratio=str(high[0])),flush=True)
if __name__=='__main__':
 for d,b in[(2,1),(4,1),(6,1),(8,1),(4,2),(4,3),(4,4)]:probe(d,b)
