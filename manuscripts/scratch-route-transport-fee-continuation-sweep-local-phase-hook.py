"""Same-original-frame directed-hook changes on each true sweep column.
No per-phase input refresh; records one actual marked history throughout.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
from math import log,log1p
import numpy as np

def module(name,file):
 s=spec_from_file_location(name,Path(__file__).with_name(file));m=module_from_spec(s);s.loader.exec_module(m);return m
S=module('SWEEP','scratch-route-global-word-continuation-residue-sweep.py')
H=module('HOOK','scratch-route-global-word-continuation-fullary-hook.py')
D=module('COUNTS','scratch-route-transport-fee-continuation-degree-directed.py')

def directed(a,r,valuation):
 q=len(a);stride=2**valuation;d=q//stride;b=stride;chain=r%stride;aa=a[chain::stride]
 z=b+np.roll(aa,1)-aa;z[0]+=1;assert min(z)>=0 and sum(z)==b*d+1
 tree=H.tree(z.tolist(),b);rr=(r-chain)//stride;ratio=H.ratio(tree,rr);h=ratio['h']
 return log(h/ratio['s'])+sum(log1p(h/tree['size'][v])for v in ratio['path'])

def valuation(g):return (g&-g).bit_length()-1

def marked(a,r,word):
 q=len(a);ids=np.arange(q);rows=[];degree=valuation(word[0]);start=directed(a,r,degree);fee=0
 for g in word:
  if valuation(g)!=degree:
   end=directed(a,r,degree);rows.append((degree,fee,start,end));degree=valuation(g);start=directed(a,r,degree);fee=0
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0);L=e[r]>=0;R=e[(r+s)%q]>0;assert not(L and R)
  fee+=int(L);r=(r+s*(int(R)-int(L)))%q;a=a-u+np.roll(u,-s)
 end=directed(a,r,degree);rows.append((degree,fee,start,end));return rows

def run(q,trials=30):
 rng=Random(171203+q);word=S.build(q)['word'];worst={c:(-1,None)for c in(-2,-1,-.5,0,.25,.5,1,2)}
 for trial in range(trials):
  z=np.zeros(q,dtype=np.int64)
  if trial==0:z[0]=q+1
  elif trial==1:z[q//2:]=2;z[-1]+=1
  else:
   supp=rng.sample(range(q),rng.randint(1,min(q,14)))
   for _ in range(q+1):z[rng.choice(supp)]+=1
  a=D.counts(z);f=D.trace(a,word);r=int(np.argmax(np.where(z>0,f,-10**9)))
  rows=marked(a,r,word)
  for d,fee,start,end in rows:
   for c in worst:
    residual=fee-c*(start-end)
    if residual>worst[c][0]:worst[c]=(residual,dict(q=q,trial=trial,marker=r,v2=d,fee=fee,Dstart=start,Dend=end))
 print(dict(q=q,phases=len(rows),worst={c:round(x[0],4)for c,x in worst.items()},witness=worst[1][1]),flush=True)
 return dict(q=q,worst=worst)

if __name__=='__main__':
 import sys,json
 rows=[run(q,18)for q in(tuple(map(int,sys.argv[1:]))or(16,32,64,128,256,512,1024))]
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
