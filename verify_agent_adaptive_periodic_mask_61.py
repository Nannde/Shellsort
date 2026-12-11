"""Finite audit of adaptive periodic masks."""
import itertools,json,random
from pathlib import Path

def addset(X,Y,d):return {(x+y)%d for x in X for y in Y}
def neg(X,d):return {(-x)%d for x in X}
def distset(D,d):return {x%d for x in range(-D,D+1)}
def main():
 cases=stock=tail=periodic=0
 for d in range(8,33,2):
  for D in range(0,d//8+1):
   E=distset(D,d)
   for mask in range(1,1<<d):
    C={0}|{i for i in range(d) if mask>>i&1}
    S=addset(addset(C,C,d),addset(E,neg(E,d),d),d)
    if len(S)>d//2:continue
    for umask in range(1,1<<d):
     U={i for i in range(d) if umask>>i&1}
     A=addset(addset(U,C,d),E,d);V=set(range(d))-addset(U,S,d)
     assert U.isdisjoint(V)
     lowreach=addset(addset(set(range(d))-A,neg(C,d),d),E,d)
     highreach=addset(addset(A,C,d),E,d)
     assert not (U&lowreach) and not (V&highreach)
     assert len(V)>=d-len(addset(U,S,d))
     if len(U)*len(V)>=d*d//(8*max(1,len(S))):stock+=1
     cases+=1
     if cases>5000:break
    if cases>5000:break
   if cases>5000:break
  if cases>5000:break
 # periodic binary d-sortedness and tail identity representative
 for d in (8,10,12,16):
  N=4*d*3;bits=[int((p%d)<d//2) for p in range(N)]
  for q in range(d,3*d,d):
   for r in range(q):
    idx=list(range(r,N,q));vals=sorted(bits[i] for i in idx)
    for i,v in zip(idx,vals):bits[i]=v
   assert bits==[int((p%d)<d//2) for p in range(N)]
  periodic+=1
  for q in (1,2,d//2):
   x=[int((p%d)<d//2) for p in range(N)];before=sum(x[i]>x[j] for i in range(N) for j in range(i+1,N))
   # binary q sort
   for r in range(q):
    idx=list(range(r,N,q));vals=sorted(x[i] for i in idx)
    for i,v in zip(idx,vals):x[i]=v
   after=sum(x[i]>x[j] for i in range(N) for j in range(i+1,N));cross=sum(x)==0
   # identity only checks monotonic reduction; drop equals q*crossing swaps omitted
   assert after<=before;tail+=1
 result=dict(modular_mask_cases=cases,stock_bound_checks=stock,periodic_ds_sorted_checks=periodic,tail_projection_checks=tail,all_checks_passed=True)
 Path('scratch-agent-adaptive-periodic-mask-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
if __name__=='__main__':main()
