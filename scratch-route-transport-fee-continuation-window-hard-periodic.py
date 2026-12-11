"""Same-entry true periodic hard lifts, with exact retained Ap茅ry closure."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from heapq import heappush,heappop
import numpy as np

def module(n,f):
 s=spec_from_file_location(n,Path(__file__).with_name(f));m=module_from_spec(s);s.loader.exec_module(m);return m
W=module('W','scratch-route-entropy-fee-continuation-window-sweep.py')
H=module('H','scratch-route-entropy-fee-continuation-firstband-hard.py')

def complete(d,gens,w,positions,rankperm,oddword,counts=None):
 """Public exact frontier/numeric completion. rankperm[i]=rank of position i.
 Returns status and the genuine ordinary periodic source only on success.
 """
 pos=list(positions);a=np.full(d,-10*max(w)-10*d,dtype=np.int64)
 for pp in pos:
  low=pp-d
  for r in range(d):a[r]=max(a[r],(low-w[(low-r)%d])//d+1)
 if counts is not None:a=np.array(counts,dtype=np.int64)
 conflicts=[pp for pp in pos if a[pp%d]!=pp//d]
 if conflicts:return dict(status='inconsistent_frontiers',conflicts=conflicts)
 adj=[[]for _ in range(d)];deg=[0]*d
 def edge(s,t):adj[s].append(t);deg[t]+=1
 for r in range(d):
  for g in gens:
   t=(r+g)%d;ell=(r+d*int(a[r])+g-t-d*int(a[t]))//d;assert ell>=0
   if ell==0:edge(r,t)
 order=sorted(range(len(pos)),key=rankperm.__getitem__)
 for i,j in zip(order,order[1:]):edge(pos[i]%d,pos[j]%d)
 ready=[r for r in range(d)if deg[r]==0];sigma=np.zeros(d,dtype=np.int64)
 for k in range(d):
  if not ready:return dict(status='numeric_rank_cycle')
  r=heappop(ready);sigma[r]=k
  for t in adj[r]:
   deg[t]-=1
   if not deg[t]:heappush(ready,t)
 initial=sigma-d*a;v=initial.copy();ids=np.arange(d)
 assert all(0<=int(initial[pp%d]+d*(pp//d))<d for pp in pos)
 def held(g):return np.all(v<=v[(ids+g)%d]+d*((ids+g)//d))
 assert all(held(g)for g in gens)
 fee=0
 for g in oddword:
  assert held(2*g)and held(3*g);t=(ids+g)//d;rr=(ids+g)%d;mask=v>v[rr]+d*t;L=ids[mask];T=rr[mask];assert len(set(L.tolist()+T.tolist()))==2*len(L)
  old=v.copy();v[L]=old[T]+d*t[mask];v[T]=old[L]-d*t[mask];fee+=len(L)
 return dict(status='actualnumeric_periodic',rho=fee/d,fee=fee,source=initial.tolist(),output=v.tolist(),counts=a.tolist())

def run(d):
 R=d+1;child=W.build(d//2,R,'gray');C=child['conductor'];K=max(C,R);gens=[d,R]+[2*g for g in child['word']];w=[r*R for r in range(d)]
 for h in gens[2:]:w=[min(w[r],h+w[(r-h)%d])for r in range(d)]
 runs=[];cur=[]
 for g in range(K+(K%2==0),K+d,2):
  if g<w[g%d]:cur.append(g)
  elif cur:runs.append(cur);cur=[]
 if cur:runs.append(cur)
 block=max(runs,key=len);n=2
 while n-1<=len(block):n*=2
 n//=2;m=n//2;g0=block[0];offset=m-1;pos=[2*i for i in range(m)]+[g0+2*(offset+j)for j in range(m)];p=H.hard_order(n)
 a=np.full(d,-10*d,dtype=np.int64)
 for pp in pos:
  low=pp-d
  for r in range(d):a[r]=max(a[r],(low-w[(low-r)%d])//d+1)
 if any(a[pp%d]!=pp//d for pp in pos):
  return dict(d=d,status='rankperiod_d_notpackable',n=n,K=K,conflicts=sum(a[pp%d]!=pp//d for pp in pos))
 adj=[[]for _ in range(d)];deg=[0]*d
 def edge(s,t):adj[s].append(t);deg[t]+=1
 for r in range(d):
  for g in gens:
   t=(r+g)%d;ell=(r+d*int(a[r])+g-t-d*int(a[t]))//d;assert ell>=0
   if ell==0:edge(r,t)
 order=sorted(range(n),key=p.__getitem__)
 for i,j in zip(order,order[1:]):edge(pos[i]%d,pos[j]%d)
 ready=[r for r in range(d)if deg[r]==0];sigma=np.zeros(d,dtype=np.int64)
 for k in range(d):
  if not ready:return dict(d=d,status='numeric_rank_cycle',n=n,K=K)
  r=heappop(ready);sigma[r]=k
  for t in adj[r]:
   deg[t]-=1
   if not deg[t]:heappush(ready,t)
 v=sigma-d*a;ids=np.arange(d)
 def held(g):return np.all(v<=v[(ids+g)%d]+d*((ids+g)//d))
 assert all(held(g)for g in gens)
 full=W.build(d,R,'gray');fee=0
 for g in full['word']:
  if not g%2:continue
  assert held(2*g)and held(3*g);t=(ids+g)//d;rr=(ids+g)%d;mask=v>v[rr]+d*t;L=ids[mask];T=rr[mask];assert len(set(L.tolist()+T.tolist()))==2*len(L)
  old=v.copy();v[L]=old[T]+d*t[mask];v[T]=old[L]-d*t[mask];fee+=len(L)
 return dict(d=d,status='actualnumeric_periodic',n=n,K=K,rho=fee/d)

if __name__=='__main__':
 import json,sys
 rows=[]
 for d in tuple(map(int,sys.argv[1:]))or(16,32,64,128,256,512,1024):
  r=run(d);rows.append(r);print(r,flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
