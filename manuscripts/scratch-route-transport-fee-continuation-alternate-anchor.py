"""Exact complete affine passes for alternate multiscale anchor words.
Unregistered exploratory positive construction, not an upper theorem.
"""
from math import gcd,log
from random import Random
from pathlib import Path
import importlib.util
s=importlib.util.spec_from_file_location('base',Path(__file__).with_name('scratch-route-transport-fee-continuation-multiscale.py'));b=importlib.util.module_from_spec(s);s.loader.exec_module(b)
def complete(w,g):
 q=len(w);d=gcd(q,g);k=q//d;P=k*g;U=[0]*q;D=[0]*q
 for i in range(q):
  for a in range(1,k):
   j=i+a*g;span=w[i]-b.at(w,j)
   if span>0:
    count=(span+P-1)//P;U[i]+=count;D[j%q]+=count
 out=[None]*q
 for i in range(q):
  dest=i+g*(U[i]-D[i]);r=dest%q
  assert out[r] is None
  out[r]=w[i]-(dest//q)*q
 assert all(b.at(out,i)<b.at(out,i+g) for i in range(q))
 return out,sum(U)
def run(q,trials=20):
 rng=Random(778+q);word=[(1<<k)+1 for k in range(q.bit_length()-2,0,-1)]+[2,1]
 best=None
 for trial in range(trials):
  z=[0]*q
  if trial==0:z[0]=q
  else:
   support=rng.sample(range(q),rng.randint(1,min(q,12)))
   for _ in range(q):z[rng.choice(support)]+=1
  w=b.from_chips(z,rng);total=0;fees=[]
  for g in word:
   w,W=complete(w,g);total+=W;fees.append(W/q)
  assert all(w[i]==i for i in range(q))
  if best is None or total>best[0]:best=(total,fees)
 print(dict(q=q,passes=len(word),rho=best[0]/q,overlog=best[0]/q/log(q),fees=best[1]),flush=True)
if __name__=='__main__':
 for q in [8,16,32,64,128,256]:run(q,5)
