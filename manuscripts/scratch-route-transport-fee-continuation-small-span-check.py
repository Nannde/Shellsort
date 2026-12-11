"""Actual ordinary unit packets, independent of old verifier drivers."""
from random import Random
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import numpy as np
s=spec_from_file_location('S',Path(__file__).with_name('scratch-route-entropy-fee-continuation-window-sweep.py'));S=module_from_spec(s);s.loader.exec_module(S)
s=spec_from_file_location('F',Path(__file__).with_name('scratch-route-global-word-continuation-long-period-bank.py'));F=module_from_spec(s);s.loader.exec_module(F)

def run(q,trials=10):
 n=64*q;R=q+1;rng=Random(17210+q);ids=np.arange(n);word=S.build(q,R)['word'];small=large=adj=0;passn=0
 for trial in range(trials):
  x=F.source(q,n,rng,'reverse'if trial==0 else'random')
  for g in word:
   if g>=n:continue
   left=np.flatnonzero(x[:-g]>x[g:]);right=left+g;assert not(set(left.tolist())&set(right.tolist()))
   y=x.copy();y[left]=x[right];y[right]=x[left];seen=set()
   assert np.all(y[:-R]<y[R:])
   for i in left:
    a,b=int(x[i]),int(x[i+g]);delta=a-b
    if delta*R>=g:large+=1;continue
    j=1
    while y[i+j*R]<=a:j+=1
    assert j<=delta and i+j*R<i+g
    c=int(y[i+j*R]);assert c>a and y[i+g]==a
    h=g-j*R;assert h>0 and y[i+j*R]>y[i+g]
    pair=(int(i+j*R),int(i+g));assert pair not in seen;seen.add(pair)
    if delta==1:assert j==1;adj+=1
    small+=1
   x=y;passn+=1
 return passn,small,large,adj
if __name__=='__main__':
 total=np.zeros(4,dtype=np.int64)
 for q in(8,16,32,64,128,256):total+=run(q,12)
 print(dict(actualordinaryhistories=72,matchingpasses=int(total[0]),fixed_rank_label_packets=int(total[1]),large_span_moves=int(total[2]),adjacent_rank_packets=int(total[3])))
