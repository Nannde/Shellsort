"""Alternative clean dyadic orders; sampled actual trajectories only."""
import math,random
from scratch_root_median_compression_marker import trace
from scratch_root_halfband_marker_probe import state_from_chips,median

def orders(q):
 k=q.bit_length()-1
 rev=lambda x:int(f'{x:0{k}b}'[::-1],2)
 return {'median':median(tuple(range(q))),
         'valuation':tuple(sorted(range(1,q),key=lambda x:(-(x&-x).bit_length(),x)))+(0,),
         'bitreverse':tuple(sorted(range(q),key=rev)),
         'gray':tuple(x^(x>>1) for x in range(q))}

def word(q,order):
 C=q*q;out=[]
 while C>q**1.35:
  H=C//2;out.extend(H+s for s in order);C=H
 return tuple(out)
if __name__=='__main__':
 for q in (16,32,64,128):
  rng=random.Random(q);inputs=[]
  for it in range(50):
   z=[0]*q
   if it<10:z[rng.randrange(q)]=q+1
   else:
    support=rng.sample(range(q),rng.randrange(2,min(q,10)+1))
    for _ in range(q+1):z[rng.choice(support)]+=1
   inputs.append(state_from_chips(z))
  out={}
  for name,order in orders(q).items():
   w=word(q,order);values=[trace(a,w) for a in inputs]
   out[name]={'max_marker':max(max(f) for f in values),'unweighted_sum':sum(sum(f) for f in values)}
  print(q,out,flush=True)
