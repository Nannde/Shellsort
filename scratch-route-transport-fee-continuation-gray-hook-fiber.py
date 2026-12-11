"""Try genuine q,q+1 lower-ideal realization of alternating Gray paths.
Necessary walks become witnesses only after complete actual replay.
"""
import importlib.util
from pathlib import Path
import numpy as np
from math import log,log1p
hs=importlib.util.spec_from_file_location("HOOK",Path(__file__).with_name("scratch-route-global-word-continuation-directed-hook.py"));HOOK=importlib.util.module_from_spec(hs);hs.loader.exec_module(HOOK)
from random import Random
s=importlib.util.spec_from_file_location('W',Path(__file__).with_name('scratch-route-transport-fee-continuation-gray-walk.py'));W=importlib.util.module_from_spec(s);s.loader.exec_module(W)

def periodic_shadow(a,r):
 q=len(a);p=np.arange(q)+q*a;edges=[[]for _ in range(q)];deg=[0]*q
 for s in range(q):
  t=(s+q+1)%q;ell=(int(p[s])+q+1-int(p[t]))//q;assert ell>=0
  if ell==0:edges[s].append(t);deg[t]+=1
 assert deg[r]==0;ready=[r]+[s for s in range(q)if s!=r and deg[s]==0];sigma=np.zeros(q,dtype=np.int64)
 for k in range(q):
  s=ready.pop(0);sigma[s]=k
  for t in edges[s]:
   deg[t]-=1
   if deg[t]==0:ready.append(t)
 return sigma-q*a

def periodic_numeric(x,order):
 q=len(x);ids=np.arange(q);pos=0;fees=0;named=0
 assert sorted((x%q).tolist())==list(range(q))
 for g in order:
  target=(ids+g)%q;lift=(ids+g)//q;inv=x>x[target]+lift*q;left=ids[inv];right=target[inv]
  assert len(set(left.tolist()+right.tolist()))==2*len(left)
  old=x.copy();x[left]=old[right]+lift[inv]*q;x[right]=old[left]-lift[inv]*q
  r=pos%q
  if inv[r]:pos+=g
  elif inv[(r-g)%q]:pos-=g;named+=1
  fees+=len(left);assert int(x[pos%q])+(pos//q)*q==0
 return fees/q,named

def realize(n,events,verify=True):
 q=2*n;H=q*(q-1)//2;I=range(H,H+n);order=[H+x for x in W.G.reflected_indices(n)]
 S={0};T=set();p=0
 for t,g,role,dest in events:
  (T if role=='R'else S).add(dest)
 # In coordinate system sinks are H+T, sources S. All other vertices
 # adjacent to a selected sink must begin LOW; all other adjacent to a
 # selected source must begin HIGH, making them genuinely inert.
 low={H+t for t in T};high=set(S)
 for t in T:
  for i in range(n):
   src=t-i
   if src not in S:low.add(src)
 for x in S:
  for i in range(n):
   sink=x+i
   if sink not in T:high.add(H+sink)
 low.update((-q,-q-1)) # upper q and q+1 legality of key initially at0
 a=np.full(q,-10*q,dtype=np.int64)
 for x in low:a[x%q]=max(a[x%q],x//q+1)
 # Downward closure under q+1.
 change=True
 while change:
  change=False
  for r in range(q):
   prev=(r-1)%q;need=int(a[r])-(2 if r==0 else 1)
   if a[prev]<need:a[prev]=need;change=True
 if any(x<x%q+q*int(a[x%q])for x in high):return None
 assert a[0]==0
 z=1+np.roll(a,1)-a;z[0]+=1
 if z[0]<1:return None
 origin=a.copy();norm=origin-int(min(origin));tree=HOOK.from_counts(norm)
 rr=(-q*int(min(origin)))%(q+1);ratio=HOOK.rank_edge_ratio(tree,rr)
 hh=ratio['remaining_size'];pathset=set(ratio['growing_path']);
 hook_events=[]
 for et,eg,erole,edest in events:
  src=edest if erole=='L'else edest-eg
  node=(src-q*int(min(origin)))%(q+1)
  hook_events.append((erole,node,node in pathset,tree['size'][node]))
 hook_delta=log(hh/ratio['shrinking_size'])+sum(log1p(hh/tree['size'][v])for v in ratio['growing_path'])
 if not verify:
  fee=sum(k=='L'for t,g,k,dest in events)
  return dict(q=q,fee=fee,hook_delta=hook_delta,hook_residual=fee-hook_delta,initial_chips=z.tolist())
 ids=np.arange(q);r=0;actual=[]
 for step,g in enumerate(order):
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0)
  # Real retained parents at both adjacent thresholds.
  for h in (2*g,3*g):
   tt,ss=divmod(h,q);assert np.all(a-np.roll(a,ss)-tt-(ids<ss)<=0)
   aa=a.copy();aa[r]+=1;assert np.all(aa-np.roll(aa,ss)-tt-(ids<ss)<=0)
  L=e[r]>=0;R=e[(r+s)%q]>0;assert not(L and R)
  if L or R:actual.append((step,g-H,'L'if L else'R'))
  r=(r+s*(int(R)-int(L)))%q;a=a-u+np.roll(u,-s)
 expected=[(t,g,k)for t,g,k,dest in events]
 periodic_rho,numeric_named=periodic_numeric(periodic_shadow(origin,0),order)
 assert numeric_named==sum(k=='L'for t,g,k in actual)
 return dict(expected=expected,actual=actual,match=actual==expected,q=q,fee=sum(k=='L'for t,g,k in actual),initial_chips=z.tolist(),ordinary_periodic_rho=periodic_rho,hook_delta=hook_delta,hook_residual=sum(k=='L'for t,g,k in actual)-hook_delta,hook_event_sources=hook_events,hook_h=hh,hook_growing_path=[(v,tree['size'][v])for v in ratio['growing_path']])

if __name__=='__main__':
 import sys,json
 rows=[]
 for n in tuple(map(int,sys.argv[1:]))or(8,16,32,64,128,256):
  rng=Random(17200+n);best=None;feasible=0;matches=0
  for tr in range(200):
   ev=W.greedy(W.G.reflected_indices(n),rng,0 if tr==0 else rng.random()*.7,cover=True,greedy_constraints=True)
   if not ev:continue
   a=realize(n,ev,False)
   if a is None:continue
   feasible+=1
   if best is None or a['hook_residual']>best['hook_residual']:best=a;bestevents=ev
  if best is not None:best=realize(n,bestevents,True);assert best['match']
  print(dict(n=n,feasible=feasible,matching_paths=matches,bestfee=best['fee']if best else None,match=best['match']if best else None,hookdelta=best['hook_delta']if best else None,residual=best['hook_residual']if best else None,ordinaryrho=best['ordinary_periodic_rho']if best else None),flush=True)
  if best:rows.append(best)
 Path(__file__).with_name('scratch-route-transport-fee-continuation-gray-hook-fiber.json').write_text(json.dumps(rows),encoding='utf8')
