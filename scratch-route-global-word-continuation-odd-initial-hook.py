"""True even-entry odd-phase rank dual with parent-minus-children hooks."""
from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction
from math import log
def load(n,p):
 s=spec_from_file_location(n,p);m=module_from_spec(s);s.loader.exec_module(m);return m
S=load('S','scratch-route-global-word-continuation-residue-sweep.py')
H=load('H','scratch-route-global-word-continuation-fullary-hook.py')
C=load('C','scratch-route-global-word-continuation-helix-coarsening.py')
D=load('D','scratch-route-word-selection-direct-quotient.py')

def ratioK(a,b):
 z=C.chips(a,b);ev,od=C.children(z)
 return Fraction(H.tree(z,b)['hook'],H.tree(ev,2*b)['hook']*H.tree(od,2*b)['hook'])

def run(d,b):
 out=S.build(d,b=b);ww=out['word'];cut=next((i for i,g in enumerate(ww)if g%2),len(ww))
 entry=(d,b*d+1)+ww[:cut];odd=ww[cut:]
 graph=D.direct_quotient(entry,odd,q=d,max_states=100000,max_edges=1000000,max_work=50000000)
 if graph['status']!='exact':print(dict(d=d,b=b,status=graph['status']),flush=True);return
 kk=[ratioK(a,b)for a in graph['states']]
 for alpha in(0,.25,.5,1,2):
  worst=max((f-alpha*log(kk[v]/kk[u]),u,v,r,f,kk[v]/kk[u])for u,v,r,f in graph['edges'])
  print(dict(d=d,b=b,states=len(kk),odd=odd,alpha=alpha,maxresidual=worst[0],witness_fee=worst[4],witness_Kratio=str(worst[5])),flush=True)

if __name__=='__main__':
 for d,b in((4,1),(4,2),(4,4),(4,8),(8,1),(8,2)):run(d,b)
