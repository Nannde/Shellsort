"""Same-input actual q-period action for the global residue constructor."""
from importlib.util import spec_from_file_location,module_from_spec
from random import Random

def load(name,path):
 s=spec_from_file_location(name,path);m=module_from_spec(s);s.loader.exec_module(m);return m
G=load('G','scratch-route-global-word-continuation-residue-acquire.py')

def fee(v,word):
 q=len(v);W=0
 assert all(v[(r+1)%q]+q*((r+q+1)//q)>v[r]for r in range(q))
 for g in word:
  out=v[:];used=set()
  for r in range(q):
   t,s=divmod(r+g,q);right=v[s]+q*t
   if v[r]>right:
    assert r not in used and s not in used;used.update((r,s));out[r]=right;out[s]=v[r]-q*t;W+=1
  v=out
 return W

if __name__=='__main__':
 rng=Random(261017)
 for q in(16,32,64,128,256,512,1024,2048):
  sources=[[-(q-1)*r for r in range(q)]]
  for trial in range(20):
   z=[0]*q
   if trial<4:
    mass=1
    while mass<q:z[(q-mass)if trial%2 else mass]+=mass;mass*=2
    z[0]+=1
   else:
    support=rng.sample(range(q),rng.randrange(1,min(q,15)))
    for _ in range(q):z[rng.choice(support)]+=1
   a=[0]
   for r in range(1,q):a.append(a[-1]+1-z[r])
   sources.append([r-q*a[r]for r in range(q)])
   # True random rank-residue orders, respecting every zero-chip chain.
   chains=[];start=0
   for r in range(1,q):
    if z[r]:chains.append(list(range(start,r)));start=r
   chains.append(list(range(start,q)))
   ptr=[0]*len(chains);sigma=[0]*q
   for rank in range(q):
    available=[j for j in range(len(chains))if ptr[j]<len(chains[j])]
    j=rng.choice(available);sigma[chains[j][ptr[j]]]=rank;ptr[j]+=1
   sources.append([sigma[r]-q*a[r]for r in range(q)])
  for policy in('persist','cycle'):
   d=G.build(q,policy=policy);fees=[fee(v,d['word'])for v in sources]
   print(dict(q=q,policy=policy,passes=len(d['word']),canonical=fees[0]/q,same_source_max=max(fees)/q),flush=True)
