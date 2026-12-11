"""Exact common-source row schedule for paid compression; no asymptotic bound."""
from math import log
from scratch_root_periodic_entropy_fee import held,matching_pass

def word(q,a=1.35):
 c=q*(q-1);h=q//2;out=[];rows=[]
 while c>q**a:
  row=[];g=h
  while g<c:g*=3
  g//=3
  while g>=h:
   row.append(g);g//=3
  rows.append(row);out+=row
  c=(h-1)*q
  h//=2
 return rows

def run(q):
 v=tuple(-(q-1)*r for r in range(q));W=0;details=[]
 for row in word(q):
  w=0
  for g in row:
   assert held(v,2*g) and held(v,3*g)
   v,f=matching_pass(v,g);w+=f
  W+=w;details.append((row[-1],len(row),w/q))
 print(dict(q=q,rho=W/q,overlog=W/q/log(q),overlog2=W/q/log(q)**2,rows=details),flush=True)
if __name__=='__main__':
 for k in range(4,15):run(1<<k)
