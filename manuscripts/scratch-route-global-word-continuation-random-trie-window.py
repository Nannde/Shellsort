"""Random recursive residue orders on one legal static-window family.

This is an input-independent random-WORD law, not an original-input law.
No expectation upper or deterministic fixed-word selection is asserted.
"""
from random import Random
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('W','scratch-route-entropy-fee-continuation-window-sweep.py');W=module_from_spec(s);s.loader.exec_module(W)

def order(n,rng,kind='flip'):
 if n<=1:return list(range(n))
 a=[2*i for i in order((n+1)//2,rng,kind)]
 b=[2*i+1 for i in order(n//2,rng,kind)]
 if kind=='reflected':b.reverse()
 if rng.randrange(2):a,b=b,a
 return a+b

def build(d,R,rng,kind='flip'):
 if d==1:return dict(word=(),conductor=0)
 child=build(d//2,R,rng,kind);word=[2*g for g in child['word']];w=[r*R for r in range(d)]
 def acquire(g):
  nonlocal w
  assert 2*g>=w[2*g%d]and 3*g>=w[3*g%d]
  w=[min(w[r],g+w[(r-g)%d])for r in range(d)]
 for g in word:acquire(g)
 K=max(child['conductor'],R);byres={g%d:g for g in range(K,K+d)if g%2}
 for r in order(d,rng,kind):
  if r not in byres:continue
  g=byres[r]
  if g>=w[r]:continue
  acquire(g);word.append(g)
 c=max(w)-d+1;assert c<=R+max(child['conductor'],R)
 return dict(word=tuple(word),conductor=c)

if __name__=='__main__':
 from statistics import mean
 s=spec_from_file_location('P','scratch-route-global-word-continuation-residue-acquire-profile.py');P=module_from_spec(s);s.loader.exec_module(P)
 rng=Random(261017)
 for q in(16,32,64,128,256,512):
  v=W.H.hard_source(q);rows=[]
  for trial in range(60):
   out=build(q,q+1,rng);rows.append(P.fee(list(v),out['word'])/q)
  print(dict(q=q,wordlaw='independent recursive parity flips',same_hard_source_mean=mean(rows),sample_min=min(rows),sample_max=max(rows)),flush=True)
