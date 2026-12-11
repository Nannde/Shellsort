"""Cyclic logarithmic-clock potentials for one whole paid prefix; exact fees, floating diagnostics."""
from importlib.util import spec_from_file_location,module_from_spec
from math import log,sqrt
s=spec_from_file_location('D','scratch-route-word-selection-direct-quotient.py');D=module_from_spec(s);s.loader.exec_module(D)

def median(b):
 if not b:return []
 m=len(b)//2
 return [b[m]]+median(b[:m])+median(b[m+1:])
def build(q):
 w=[r*(q+1) for r in range(q)];c=q*(q-1);out=[]
 while c>q**1.35:
  H=(c+1)//2;b=[g for g in range(H,H+q)if g<w[g%q]]
  for g in median(b):
   assert 2*g>=w[2*g%q] and 3*g>=w[3*g%q]
   w=[min(w[r],g+w[(r-g)%q])for r in range(q)];out.append(g)
  c=max(w)-q+1
 return out

def run(q):
 word=build(q);G=D.direct_quotient((q,q+1),word,q=q,max_states=100000,max_edges=1000000,max_work=None)
 assert G['status']=='exact'
 for name,phi in [('log',[-log(1+j) for j in range(q)]),('log2',[-log(1+j)**2 for j in range(q)]),('log3',[-log(1+j)**3 for j in range(q)]),('sqrt',[-sqrt(j)for j in range(q)])]:
  L=max(phi[j]-phi[(j+1)%q]for j in range(q));phi=[p/max(1,L)for p in phi]
  hs=[]
  for a in G['states']:
   z=[2+a[-1]-a[0]]+[1+a[r-1]-a[r]for r in range(1,q)]
   hs.append(max(sum(z[r]*phi[(r-t)%q]for r in range(q))for t in range(q)))
  mx=max(f+hs[u]-hs[v]for u,v,r,f in G['edges'])
  print(dict(q=q,name=name,wordpasses=len(word),states=len(hs),max_dual_residual=mx),flush=True)
if __name__=='__main__':
 for q in range(4,11):run(q)
