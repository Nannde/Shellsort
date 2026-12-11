"""Fresh adversarial SAME-input static wholeword rank-edge search.
Every proposal retains genuine q,q+1 order and legal next rank.
Finite discovery only; no upper bound is asserted.
"""
import importlib.util,random,time,math,json
import numpy as np
s=importlib.util.spec_from_file_location('L','scratch-route-inverse-pressure-checkpoint-hook-lp.py');L=importlib.util.module_from_spec(s);s.loader.exec_module(L)
def valid(a):
 q=len(a);return all(a[(r+1)%q]<=a[r]+1+int(r==q-1)for r in range(q))
def legal(a,r):return a[r]<a[(r-1)%len(a)]+1+int(r==0)
def field(a,r,word):
 q=len(a);a=np.array(a,dtype=np.int64);ids=np.arange(q);f=0
 for g in word:
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0)
  ll=e[r]>=0;rr=e[(r+s)%q]>0;assert not(ll and rr)
  if ll:f+=1;r=(r-s)%q
  elif rr:r=(r+s)%q
  a=a-u+np.roll(u,-s)
 return f

def run(q,secs):
 rng=random.Random(q+8911);word=L.P.W.build(q,q+1)['word'];best=None;start=time.monotonic();trials=0;local=0
 while time.monotonic()-start<secs:
  z=[0]*(q+1)
  for k in range(q):z[rng.randrange(q+1)]+=1
  a=L.P.chips_to_counts(z);r=rng.choice([i for i in range(q)if legal(a,i)]);f=field(a,r,word);h=L.eta(a,r);val=f-.1*h
  for it in range(200):
   b=list(a)
   for _ in range(1 if rng.random()<.8 else rng.randrange(2,8)):
    i=rng.randrange(q);b[i]+=rng.choice([-1,1])
    if not valid(b):b[i]-=b[i]-a[i];break
   v=min(b);b=tuple(x-v for x in b)
   if not valid(b):continue
   rr=r if rng.random()<.85 and legal(b,r)else rng.choice([i for i in range(q)if legal(b,i)])
   ff=field(b,rr,word);hh=L.eta(b,rr);vv=ff-.1*hh;trials+=1
   if best is None or(ff-hh)>best['residual']:
    fullf,etas,cp=L.field(b,rr,L.P.W.build(q,q+1));assert fullf==ff
    best=dict(q=q,fee=ff,initial_hook=hh,residual=ff-hh,normalized_residual=(ff-hh)/math.log(q+1),counts=b,r=rr,checkpoint_indices=cp,checkpoint_etas=etas)
   if vv>=val or rng.random()<math.exp(min(0,(vv-val)/.2)):a,r,f,h,val=b,rr,ff,hh,vv
   if time.monotonic()-start>=secs:break
 print({k:v for k,v in best.items()if k not in('counts','checkpoint_indices','checkpoint_etas')},'trials',trials,flush=True);best['trials']=trials;return best
if __name__=='__main__':
 import sys
 out=[run(q,12)for q in map(int,sys.argv[1:]or['32','64','128'])]
 open('scratch-route-inverse-pressure-adversarial-static.json','w').write(json.dumps(out,indent=2))
