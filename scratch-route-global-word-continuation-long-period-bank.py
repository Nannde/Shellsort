"""True non-q-periodic ordinary histories and all-rank integrated banks.

Initial sources are finite q,q+1-poset linear extensions, rank-separated
periodically. No periodic-average-to-ordinary reduction is assumed.
"""
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
from math import log
import heapq
import numpy as np
s=spec_from_file_location('S','scratch-route-global-word-continuation-residue-sweep.py');S=module_from_spec(s);s.loader.exec_module(S)
s=spec_from_file_location('H','scratch-route-entropy-fee-continuation-firstband-hard.py');H=module_from_spec(s);s.loader.exec_module(H)

def source(q,n,rng,mode):
 degree=np.zeros(n,dtype=np.int64)
 for h in(q,q+1):degree[h:]+=1
 ready=[]
 for i in range(min(q,n)):heapq.heappush(ready,((-i if mode=='reverse'else rng.random()),i))
 v=np.empty(n,dtype=np.int64)
 for rank in range(n):
  _,i=heapq.heappop(ready);v[i]=rank
  for h in(q,q+1):
   j=i+h
   if j<n:
    degree[j]-=1
    if not degree[j]:heapq.heappush(ready,((-j if mode=='reverse'else rng.random()),j))
 return v

def finite_restriction(v,n):
 p=len(v);raw=np.asarray([int(v[i%p])+p*(i//p)for i in range(n)],dtype=np.int64)
 return np.argsort(np.argsort(raw)).astype(np.int64)

def held(v,g):
 n=len(v);ids=np.arange(n);return np.all(v<v[(ids+g)%n]+n*((ids+g)//n))

def banks(v,q):
 n=len(v);assert n%q==0
 inverse=np.argsort(v);z=np.ones(q,dtype=np.int64);z[0]=2
 phi=[0.]+[k*log(k)for k in range(1,q+2)];value=phi[2];total=0.
 for p in inverse:
  total+=value;r=int(p%q);s=(r+1)%q
  value-=phi[z[r]]+phi[z[s]];z[r]-=1;z[s]+=1
  assert z[r]>=0;value+=phi[z[r]]+phi[z[s]]
 assert z.tolist()==[2]+[1]*(q-1)
 ids=np.arange(n)
 FF=[]
 for h in(q,q+1):
  diff=v[(ids+h)%n]+n*((ids+h)//n)-v
  assert min(diff)>0;FF.append(float(np.mean(np.log(h/diff))))
 return total/(q*n),sum(FF)

def run(q,n,trials=10):
 rng=Random(261017+q);word=S.build(q)['word'];worst=None;maxrho=0.
 for trial in range(trials):
  if trial==0:v=finite_restriction([-(q-1)*r for r in range(q)],n)
  elif trial==1:v=finite_restriction(H.hard_source(q),n)
  else:v=source(q,n,rng,'reverse'if trial==2 else'random')
  assert held(v,q)and held(v,q+1)
  ids=np.arange(n);degree=(word[0]&-word[0]).bit_length()-1;initial=banks(v,q);fee=0
  def record():
   end=banks(v,q);drop=sum(initial)-sum(end)
   assert drop>=-1e-8
   rho=fee/n;return dict(q=q,period=n,trial=trial,v2=degree,rho=rho,drop=drop,ratio=max(0,rho-1)**2/max(drop*log(q),1e-20))
  for g in word:
   dd=(g&-g).bit_length()-1
   if dd!=degree:
    row=record()
    maxrho=max(maxrho,row['rho'])
    if worst is None or row['ratio']>worst['ratio']:worst=row
    degree=dd;initial=banks(v,q);fee=0
   assert held(v,2*g)and held(v,3*g)
   target=(ids+g)%n;lift=(ids+g)//n;mask=v>v[target]+n*lift;left=ids[mask];right=target[mask]
   assert len(set(left.tolist()+right.tolist()))==2*len(left)
   old=v.copy();v[left]=old[right]+n*lift[mask];v[right]=old[left]-n*lift[mask];fee+=len(left)
  row=record()
  maxrho=max(maxrho,row['rho'])
  if worst is None or row['ratio']>worst['ratio']:worst=row
 print(dict(worst=worst,max_phase_rho=maxrho),flush=True)

if __name__=='__main__':
 for q in(16,32,64,128):run(q,64*q,12)
