"""Bounded exact reachable-law closure for the generic coupled-bank capacity gate."""
from itertools import product
from collections import deque
from fractions import Fraction
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json,time
s=spec_from_file_location('c','scratch-agent-oct27-joint-geometry-coupled-raw-bank.py');c=module_from_spec(s);s.loader.exec_module(c)

def explore(K,cap=100000):
 q=1<<K;params=c.parameters(K);pairs=c.couplings(K,params);initial=tuple(c.period(K,E) for E in params);D=max(abs(v-i) for row in initial for i,v in enumerate(row));queue=deque([initial]);seen={initial:()};cache={};pot={};best=Fraction();witness=None;edges=0;finished=True;started=time.time()
 def Phi(T):
  if T not in pot:pot[T]=c.bank(T,pairs,q,q)
  return pot[T]
 while queue:
  T=queue.popleft();p=Phi(T)
  for g in range(1,2*D):
   U=[];W=0
   for v in T:
    if (v,g) not in cache:
     z,w=c.o.infinite_pass(v,g);cache[v,g]=(tuple(z),w)
    z,w=cache[v,g];U.append(z);W+=w
   if not W:continue
   U=tuple(U);pn=Phi(U);assert pn<=p;fee=Fraction(W,q*len(T));score=(p-pn)/(1+fee);edges+=1
   if score>best:best=score;witness=dict(word=list(seen[T]) +[g],drop=[(p-pn).numerator,(p-pn).denominator],mean_fee=[fee.numerator,fee.denominator],ratio=[score.numerator,score.denominator])
   if U not in seen:
    if len(seen)>=cap:finished=False;continue
    seen[U]=seen[T]+(g,);queue.append(U)
  if time.time()-started>45:
   finished=False;break
 return dict(K=K,states=len(seen),remaining=len(queue),edges=edges,complete=finished and not queue,max_ratio=[best.numerator,best.denominator],witness=witness,seconds=time.time()-started)
def main():
 rows=[]
 for K in (2,3):
  row=explore(K);rows.append(row);print(json.dumps(row),flush=True)
 Path('scratch-agent-oct27-joint-geometry-coupled-bank-reachable-audit.json').write_text(json.dumps(dict(rows=rows,scope='Exact finite-state actual periodic laws. A capped/incomplete closure is not a universal capacity certificate. No asymptotic inference.'),indent=2),encoding='utf-8')
if __name__=='__main__':main()
