"""New all-scale spatial bank, exact ordinary affine matching probes.
No frozen verifier is run or imported. Exploratory fee ratios are not bounds.
"""
from math import log
from random import Random
from pathlib import Path
import json

def at(w,i):
 k,r=divmod(i,len(w));return w[r]+k*len(w)
def from_chips(z,rng=None):
 q=len(z);assert sum(z)==q
 a=[0]
 for r in range(1,q):a.append(a[-1]+1-z[r])
 tau=sum(a)
 sigma=list(range(q))
 if rng is not None:
  # Only z_r=0 forces the strict residue-rank relation sigma[r-1]<sigma[r].
  available=[r for r in range(q) if r==0 or z[r]>0]
  for rank in range(q):
   r=available.pop(rng.randrange(len(available)));sigma[r]=rank
   if r+1<q and z[r+1]==0:available.append(r+1)
 out=[sigma[i]-q*a[i]+tau for i in range(q)]
 assert all(at(out,i)<at(out,i+q+1) for i in range(q))
 return out
def chips_at(w,u):
 q=len(w);a=[(u-wr+q-1)//q for wr in w]
 return [2+a[-1]-a[0]]+[1+a[r-1]-a[r] for r in range(1,q)]
def profile(z,L):return [sum(z[(r-j)%len(z)] for j in range(L)) for r in range(len(z))]
def square(w,L):return sum(sum(v*v for v in profile(chips_at(w,u),L)) for u in range(len(w)))
def ent(w,L):
 q=len(w);M=q+1
 return sum(sum(v*log(v*q/(L*M)) for v in profile(chips_at(w,u),L) if v) for u in range(q))/(q*L)
def passed(w,g):
 q=len(w)
 left=[at(w,i-g)>w[i] for i in range(q)]
 right=[w[i]>at(w,i+g) for i in range(q)]
 assert not any(a and b for a,b in zip(left,right))
 return [at(w,i-g) if left[i] else at(w,i+g) if right[i] else w[i] for i in range(q)],sum(left)
def compositions(m,k):
 if k==1:yield (m,);return
 for a in range(m+1):
  for b in compositions(m-a,k-1):yield (a,)+b

def run(q,trials=100):
 rng=Random(99117+q);states=compositions(q,q) if q<=6 else None
 if states is None:
  def samples():
   for trial in range(trials):
    z=[0]*q
    support=rng.sample(range(q),rng.randint(1,min(q,12)))
    for _ in range(q):z[rng.choice(support)]+=1
    yield z
  states=samples()
 n=zero=allzero=0;best=None;scales=[1];L=2
 while L<q:scales.append(L);L*=2
 for z in states:
  w=from_chips(z,rng)
  for g in range(q,q*(q-1)):
   if not all(at(w,i)<at(w,i+k*g) for k in (2,3) for i in range(q)):continue
   out,W=passed(w,g)
   if not W:continue
   n+=1
   sq0=square(w,1)-square(out,1)
   if sq0:continue
   zero+=1
   losses={L:square(w,L)-square(out,L) for L in range(1,q)}
   assert min(losses.values())>=0
   if not max(losses.values()):
    allzero+=1
    if best is None:best=dict(q=q,g=g,chips=list(z),input=w,output=out,W=W,losses=losses)
 print(dict(q=q,positive=n,single_site_invisible=zero,all_scale_invisible=allzero,first=best),flush=True)
 return dict(q=q,positive=n,single_site_invisible=zero,all_scale_invisible=allzero,first=best)
if __name__=='__main__':
 import sys
 rows=[run(q,30) for q in (tuple(map(int,sys.argv[1:])) or (3,4,5,6,8,12,16,24,32))]
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
