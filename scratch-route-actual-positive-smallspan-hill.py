"""Same-source small-span pressure, always preserving true q,R entry.
Exploratory source search only, never an upper or a finite-to-all-N proof.
"""
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
import math

s=spec_from_file_location('TB','scratch-route-global-positive-two-bank.py')
TB=module_from_spec(s);s.loader.exec_module(TB)

def score(v,word,L):
 q=len(v);paid=0;total=0
 for g in word:
  for r in range(q):
   lift,t=divmod(r+g,q);d=v[r]-v[t]-q*lift
   paid+=L<=d<2*L;total+=d>0
  v,w=TB.matching(v,g)
 return paid,total

def run(q,L=1,steps=3000):
 rng=Random(817541+q+L);word=TB.build(q,q+1)['word'];best=None
 for trial,initial in enumerate(TB.samples(q,rng)):
  v=initial[:];current=score(v,word,L);local=(current,v[:])
  for t in range(steps):
   i,j=rng.sample(range(q),2);a=v[i]%q;b=v[j]%q
   candidate=v[:];candidate[i]+=b-a;candidate[j]+=a-b
   if not TB.held(candidate,q+1):continue
   nxt=score(candidate,word,L);temperature=max(.03,1-t/steps)
   if nxt[0]>=current[0]or rng.random()<math.exp((nxt[0]-current[0])/temperature):
    v,current=candidate,nxt
   if current[0]>local[0][0]:local=(current,v[:])
  if best is None or local[0][0]>best[0][0]:best=local
 print(dict(q=q,L=L,rankspan_bin_fee=best[0][0],rho=best[0][0]/q,
            totalrho=best[0][1]/q,source=best[1]if q<=64 else None),flush=True)

if __name__=='__main__':
 import sys
 q=int(sys.argv[1])if len(sys.argv)>1 else 64
 L=int(sys.argv[2])if len(sys.argv)>2 else 1
 steps=int(sys.argv[3])if len(sys.argv)>3 else 1000
 run(q,L,steps)
