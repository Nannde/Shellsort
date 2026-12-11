"""Whole true odd-phase ordinary fee versus shared rank-integrated banks.
All checkpoints use one genuine affine numeric source and one fixed word.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
from math import log
import numpy as np

def module(name,file):
 s=spec_from_file_location(name,Path(__file__).with_name(file));m=module_from_spec(s);s.loader.exec_module(m);return m
S0=module('SWEEP','scratch-route-entropy-fee-continuation-window-sweep.py')
class S:
 @staticmethod
 def build(q):return S0.build(q,q+1,'gray')
HARD=module('HARD','scratch-route-entropy-fee-continuation-firstband-hard.py')

def held(v,g):
 q=len(v);ids=np.arange(q);return np.all(v<=v[(ids+g)%q]+q*((ids+g)//q))

def shadow(z,rng):
 q=len(z);a=np.zeros(q,dtype=np.int64);a[1:]=np.cumsum(1-z[1:]);p=np.arange(q)+q*a
 children=[[]for _ in range(q)];deg=np.zeros(q,dtype=np.int64)
 for r in range(q):
  t=(r+1)%q;ell=(int(p[r])+q+1-int(p[t]))//q;assert ell>=0
  if ell==0:children[r].append(t);deg[t]+=1
 ready=list(np.flatnonzero(deg==0));sigma=np.zeros(q,dtype=np.int64)
 for k in range(q):
  j=rng.randrange(len(ready));r=ready.pop(j);sigma[r]=k
  for t in children[r]:
   deg[t]-=1
   if deg[t]==0:ready.append(t)
 v=sigma-q*a;assert held(v,q+1)
 return v

def phi(x):
 out=np.zeros_like(x,dtype=float);nz=x>0;out[nz]=x[nz]*np.log(x[nz]);return out

def banks(v,length=1):
 q=len(v);ids=np.arange(q)
 # Exact projection over ALL q true rank cuts, not one independently chosen.
 prev=np.roll(v,length).copy();prev[:length]-=q;diff=length*q+v-prev;k=diff//q;rem=diff%q
 B=float(np.mean((1-rem/q)*phi(k)+(rem/q)*phi(k+1)))/length
 FR=float(np.mean(np.log((q+1)/(v[(ids+1)%q]+q*((ids+q+1)//q)-v))))
 return B,FR

def run(q,trials=30):
 rng=Random(171789+q);ww=S.build(q)['word'];ids=np.arange(q);maxrat=-1;best=None;allrows=[]
 for tr in range(trials+5):
  z=np.zeros(q,dtype=np.int64)
  if tr==0:z[0]=q+1
  elif tr==1:z[q//2:]=2;z[-1]+=1
  elif tr==2:z[:]=1;z[0]+=1
  else:
   supp=rng.sample(range(q),rng.randint(1,min(q,20)))
   for _ in range(q+1):z[rng.choice(supp)]+=1
  v=shadow(z,rng)
  if tr>=trials:
   base=q*4
   if tr==trials:v=np.arange(q,dtype=np.int64);v[::2]+=q;v[1::2]-=q
   elif tr==trials+1:
    v=np.arange(q,dtype=np.int64);v[::4]+=q+1;v[1::4]+=q//2+1;v[2::4]-=2;v[3::4]+=q//2
   elif tr==trials+2:
    v=np.arange(q,dtype=np.int64);v[q//2:]-=q*(q//2);v[:q//2]+=q*(q//2)
   elif tr==trials+3:
    v=np.arange(q,dtype=np.int64);v[0]+=q*(q-1);v[1:]-=q
   else:v=np.array(HARD.hard_source(q),dtype=np.int64)
   if not held(v,q+1)or sorted((v%q).tolist())!=list(range(q)):continue
  degree=(ww[0]&-ww[0]).bit_length()-1;start=banks(v,2**degree);fee=0
  def record(d,fee,start,v):
   end=banks(v,2**d);drops=(start[0]-end[0],start[1]-end[1]);assert min(drops)>-1e-9,(q,tr,d,start,end)
   rho=fee/q;loss=drops[0];ratio=max(0,rho-1)**2/max(loss,1e-20)
   return dict(q=q,trial=tr,v2=d,rho=rho,Bdrop=drops[0],FRdrop=drops[1],sqrt_ratio=ratio)
  for g in ww:
   dd=(g&-g).bit_length()-1
   if dd!=degree:
    row=record(degree,fee,start,v);allrows.append(row)
    if row['sqrt_ratio']>maxrat:maxrat=row['sqrt_ratio'];best=row
    degree=dd;fee=0;start=banks(v,2**degree)
   assert held(v,2*g)and held(v,3*g)
   t=(ids+g)//q;s=(ids+g)%q;mask=v>v[s]+t*q;left=ids[mask];right=s[mask];assert len(set(left.tolist()+right.tolist()))==2*len(left)
   old=v.copy();v[left]=old[right]+t[mask]*q;v[right]=old[left]-t[mask]*q;fee+=len(left)
  row=record(degree,fee,start,v);allrows.append(row)
  if row['sqrt_ratio']>maxrat:maxrat=row['sqrt_ratio'];best=row
 print(dict(q=q,max_phase_rho=max(r['rho']for r in allrows),sqrt_ratio=maxrat,witness=best),flush=True)
 return allrows

if __name__=='__main__':
 import sys,json
 rows=[]
 for q in(tuple(map(int,sys.argv[1:]))or(16,32,64,128,256,512,1024)):rows+=run(q,30)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
