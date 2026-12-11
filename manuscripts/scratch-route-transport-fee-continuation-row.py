"""Actual smooth-prefix fees grouped by the fixed 2-adic gap row."""
import importlib.util
from pathlib import Path
from random import Random
from collections import defaultdict
s=importlib.util.spec_from_file_location('base',Path(__file__).with_name('scratch-route-transport-fee-continuation-multiscale.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def word(q):
 gaps=[];p=1;a=0
 while p<q*q:
  g=p;b=0
  while g<q*q:
   if g>=q and g//q<g%q:gaps.append((g,a,b))
   b+=1;g*=3
  a+=1;p*=2
 return sorted(gaps,reverse=True)
def run(q,trials=15):
 rng=Random(55117+q);worst=None
 for tr in range(trials):
  z=[0]*q
  if tr==0:z[0]=q
  elif tr==1:z=[0]*(q//2)+[2]*(q//2)
  else:
   support=rng.sample(range(q),rng.randint(1,min(q,12)))
   for _ in range(q):z[rng.choice(support)]+=1
  w=m.from_chips(z,rng);rows=defaultdict(lambda:[0.,0.,0]);total=0
  for g,a,b in word(q):
   assert all(m.at(w,i)<m.at(w,i+k*g) for k in [2,3] for i in range(q))
   w,W=m.passed(w,g);rho=W/q;rows[a][0]+=rho;rows[a][1]+=rho*rho;rows[a][2]+=W>0;total+=W
  score=max(v[0] for v in rows.values())
  if worst is None or score>worst['max_row_rho']:worst=dict(q=q,trial=tr,totalrho=total/q,max_row_rho=score,rows=dict(rows))
 print(worst,flush=True)
if __name__=='__main__':
 for q in [16,32,64,128,256,512,1024,2048,4096]:run(q,8)
