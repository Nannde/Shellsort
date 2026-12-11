"""Reverse only legal full smooth-prefix count folds, exact forward replay."""
import importlib.util
from pathlib import Path
from random import Random
import numpy as np
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-transport-fee-continuation-degree-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def F(a,g):
 q=len(a);ids=np.arange(q);t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0);return a-u+np.roll(u,-s)
def valid(a,r,gaps):
 q=len(a);ids=np.arange(q)
 z=1+np.roll(a,1)-a;z[0]+=1
 if min(z)<0 or z[r]<1:return False
 for g in gaps:
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s)
  if max(e)>0 or e[r]>=0:return False # raw next-key order: source r cannot be tight below predecessor
 return True

def run(q,trials=100):
 rng=Random(q+78117);ww=m.word(q);best=None
 for tr in range(trials):
  z=np.ones(q,dtype=np.int64)
  if tr%2==0:z[:q//2]=0;z[q//2:]=2
  else:
   z[:]=0;support=rng.sample(range(q),min(q,8))
   for _ in range(q):z[rng.choice(support)]+=1
  z[rng.randrange(q)]+=1
  a=m.counts(z)
  for g in ww:a=F(a,g)
  rrs=[rr for rr in range(q) if valid(a,rr,ww)];assert rrs;r=rng.choice(rrs);fee=0;events=[]
  for j in range(len(ww)-1,-1,-1):
   g=ww[j];t,s=divmod(g,q);after=a.copy();rr=r
   # Try both orientations in a randomized priority. Each must preserve the entire real prior order set.
   choices=[('L',(r+s)%q),('R',r)]
   if rng.random()<.2:choices.reverse()
   for direction,src in choices:
    k=(src-s)%q
    if src==k:continue
    lam=t+int(src<s);candidate=a.copy();candidate[src]=a[k]+lam;candidate[k]=a[src]-lam
    mark=src if direction=='L' else k
    if np.array_equal(candidate,a) and mark==r:continue
    if not valid(candidate,mark,ww[:j]):continue
    if not np.array_equal(F(candidate,g),after):continue
    ids=np.arange(q);e=candidate-np.roll(candidate,s)-t-(ids<s)
    L=e[mark]>=0;R=e[(mark+s)%q]>0
    if (mark+s*(int(R)-int(L)))%q!=rr:continue
    if direction=='L' and not L:continue
    if direction=='R' and not R:continue
    a=candidate;r=mark;fee+=int(L);events.append((g,direction));break
   # Background unfolding is an actual checked inverse branch on the SAME pass.
   for src in rng.sample(range(q),min(q,12)):
    k=(src-s)%q
    if src==k or r in (src,k) or rng.random()<.45:continue
    lam=t+int(src<s);candidate=a.copy();candidate[src]=a[k]+lam;candidate[k]=a[src]-lam
    if not valid(candidate,r,ww[:j]):continue
    if not np.array_equal(F(candidate,g),after):continue
    ids=np.arange(q);e=candidate-np.roll(candidate,s)-t-(ids<s)
    L=e[r]>=0;R=e[(r+s)%q]>0
    if (r+s*(int(R)-int(L)))%q!=rr:continue
    a=candidate
  z=1+np.roll(a,1)-a;z[0]+=1
  actual=int(m.trace(a,ww)[r]);assert actual==fee
  if best is None or fee>best['fee']:best=dict(q=q,fee=fee,r=r,events=list(reversed(events)),chips=z.tolist())
 print({k:v for k,v in best.items() if k!='chips'},flush=True)
 return best
if __name__=='__main__':
 import json,sys
 rows=[run(q,100) for q in (tuple(map(int,sys.argv[1:])) or (16,32,64,128,256,512))]
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
