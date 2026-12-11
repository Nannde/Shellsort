"""Pure input-independent balanced-bit staticwindow word law.
Conductor and actual parents unchanged across every sampled word.
"""
from random import Random
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
s=spec_from_file_location('W',Path(__file__).with_name('scratch-route-entropy-fee-continuation-window-sweep.py'));W=module_from_spec(s);s.loader.exec_module(W)

def bit_order(n,rng):
 if n==1:return(0,)
 first=rng.randrange(2)
 return tuple(2*r+first for r in bit_order(n//2,rng))+tuple(2*r+1-first for r in bit_order(n//2,rng))

def build(d,R,seed=0):
 rng=Random(seed)
 def rec(d,R):
  if d==1:return dict(word=(),apery=(0,),conductor=0,phases=())
  child=rec(d//2,R);word=[2*g for g in child['word']];w=[r*R for r in range(d)]
  def acquire(g):
   nonlocal w
   assert 2*g>=w[(2*g)%d] and 3*g>=w[(3*g)%d]
   w=[min(w[r],g+w[(r-g)%d])for r in range(d)]
  for g in word:acquire(g)
  C=child['conductor'];K=max(C,R);odds=[g for g in range(K,K+d)if g%2]
  # Use the global physical odd-residue coordinate; the K-dependent wrap
  # is retained. Arbitrary permutations of these truly fundamental candidates
  # preserve the root's conductor recursion, not an order-adaptive input choice.
  priority={r:i for i,r in enumerate(bit_order(d//2,rng))}
  odds.sort(key=lambda g:priority[((g-1)//2)%(d//2)])
  start=len(word)
  for g in odds:
   if g>=w[g%d]:continue
   acquire(g);word.append(g)
  c=max(w)-d+1;assert c<=R+max(C,R)
  return dict(word=tuple(word),apery=tuple(w),conductor=c,phases=child['phases']+((d,start,len(word),K),))
 return rec(d,R)

if __name__=='__main__':
 import numpy as np,sys
 s=spec_from_file_location('B',Path(__file__).with_name('scratch-route-transport-fee-continuation-sweep-bank.py'));B=module_from_spec(s);s.loader.exec_module(B)
 for q in tuple(map(int,sys.argv[1:]))or(16,32,64,128,256,512):
  source=np.array(W.H.hard_source(q),dtype=np.int64);ids=np.arange(q);fees=[];cs=[]
  for seed in range(50):
   data=build(q,q+1,seed);v=source.copy();fee=0
   for g in data['word']:
    assert B.held(v,2*g)and B.held(v,3*g)
    t=(ids+g)//q;rr=(ids+g)%q;mask=v>v[rr]+q*t;L=ids[mask];T=rr[mask];assert len(set(L.tolist()+T.tolist()))==2*len(L)
    old=v.copy();v[L]=old[T]+q*t[mask];v[T]=old[L]-q*t[mask];fee+=len(L)
   fees.append(fee/q);cs.append(data['conductor']);assert data['conductor']<=(q+1)*(q.bit_length()-1)
  print(dict(q=q,source='oneactualhardinput',samples=len(fees),meanrho=sum(fees)/len(fees),maxrho=max(fees),post_cmax=max(cs)),flush=True)
