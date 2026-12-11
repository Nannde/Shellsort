"""True finite ordinary ternary sweep: short-deadline packet capacity.
No packet is equated to a fee drop; firstheld deadlines are arithmetic only.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
import numpy as np

def module(n,f):
 s=spec_from_file_location(n,Path(__file__).with_name(f));m=module_from_spec(s);s.loader.exec_module(m);return m
T=module('T','scratch-route-global-word-continuation-ternary-window.py')
F=module('F','scratch-route-global-word-continuation-long-period-bank.py')

def run(q,trials=8):
 data=T.build(q,q+1);ww=data['word'];phases=data['phases'];lookup={g:i for i,p in enumerate(phases)for g in p['gaps']};n=64*q;R=q+1;rng=Random(171703+q);rows=[]
 # Exact semigroup compile checkpoint for each phase, preserving all acquisitions.
 w=[r*R for r in range(q)];firstheld={}
 allh={g-j*R for g in ww for j in range(1,max(1,g//R))if g-j*R>0}
 for h in allh:
  if h>=w[h%q]:firstheld[h]=-1
 for ip,p in enumerate(phases):
  for g in p['gaps']:w=[min(w[r],g+w[(r-g)%q])for r in range(q)]
  for h in allh:
   if h not in firstheld and h>=w[h%q]:firstheld[h]=ip
 for tr in range(trials):
  x=F.finite_restriction([-(q-1)*r for r in range(q)],n)if tr==0 else F.source(q,n,rng,'reverse'if tr==1 else'random');packets=[0]*len(phases);small=[0]*len(phases);fees=[0]*len(phases);labelcounts={};maxj=0
  for g in ww:
   ip=lookup[g]
   if g>=n:continue
   L=np.flatnonzero(x[:-g]>x[g:]);U=L+g;assert not(set(L.tolist())&set(U.tolist()));y=x.copy();y[L]=x[U];y[U]=x[L];fees[ip]+=len(L)
   for i in L:
    a,b=int(x[i]),int(x[i+g]);delta=a-b
    if delta*R>=g:continue
    j=1
    while y[i+j*R]<=a:j+=1
    assert j<=delta;h=g-j*R;small[ip]+=1;maxj=max(maxj,j)
    end=firstheld.get(h)
    if end is not None and end<=ip+1:
     packets[ip]+=1;labelcounts[a]=labelcounts.get(a,0)+1
   x=y
  rows.append(dict(q=q,N=n,trial=tr,totalrho=sum(fees)/n,short_deadline_packet_rho=sum(packets)/n,smallrho=sum(small)/n,max_per_original_rank=max(labelcounts.values(),default=0),maxj=maxj,phasefees=[f/n for f in fees],phasepackets=[f/n for f in packets]))
 best=max(rows,key=lambda r:r['max_per_original_rank']);print(best,flush=True);return rows
if __name__=='__main__':
 import sys,json
 rows=[]
 for q in(tuple(map(int,sys.argv[1:]))or(9,27,81,243,729)):rows+=run(q,10)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
