"""Finite CB exact fractional loads on actual entry runner inversions."""
from itertools import product,combinations
from collections import Counter,defaultdict
from fractions import Fraction
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import json
s=spec_from_file_location('c','scratch-agent-oct27-joint-geometry-coupled-raw-bank.py');c=module_from_spec(s);s.loader.exec_module(c)

def loads(arrays,pairs,g,q):
 n=len(arrays[0]);count=len(arrays);out=defaultdict(Fraction);double=0
 for j,ell,delta,matching in pairs:
  for a,b in matching:
   A,B=arrays[a],arrays[b]
   for r in range(min(g,n)):
    sites=list(range(r,n,g));ends=sorted({A[i] for i in sites}|{B[i] for i in sites})
    for lo,hi in zip(ends,ends[1:]):
     plus=[i for i in sites if A[i]<=lo<B[i]];minus=[i for i in sites if B[i]<=lo<A[i]]
     if not plus or not minus:continue
     denominator=q*delta*max(len(plus),len(minus));charge=Fraction(hi-lo,denominator)
     for p in plus:
      for m in minus:
       left,right=sorted((p,m))
       E=a if A[left]>A[right] else b
       assert (A[left]>A[right])!=(B[left]>B[right])
       out[E,left,right]+=charge
 return out

def main():
 rows=[]
 # Finite arrays include many translated copies so the denominator is literal.
 for K,word in ((3,[51,25,19,9,1]),(4,[11,25,5,3,30,4,14,21,30,1])):
  q=1<<K;n=16*q;params=c.parameters(K);pairs=c.couplings(K,params);arr=[[v[i%q]+q*(i//q) for i in range(n)] for v in [c.period(K,E) for E in params]]
  for g in word:
   if g>=n:continue
   old=c.bank(arr,pairs,n,q);L=loads(arr,pairs,g,q);before=[x[:] for x in arr];W=0
   for A in arr:
    for root in range(g,n):
     at=root;val=A[root]
     while at>=g and A[at-g]>val:A[at]=A[at-g];at-=g;W+=1
     A[at]=val
   new=c.bank(arr,pairs,n,q);pred=Fraction(4,n*len(arr))*sum(L.values(),Fraction())
   assert old-new==pred
   inv=sum(sum(A[i]>A[j] for i in range(n) for j in range(i+g,n,g)) for A in before)
   assert W==inv
   top=sorted(L.items(),key=lambda z:z[1],reverse=True)[:3]
   rows.append(dict(K=K,n=n,g=g,sample_count=len(arr),actual_moves_all_samples=W,drop=[(old-new).numerator,(old-new).denominator],fractional_total_load=[sum(L.values(),Fraction()).numerator,sum(L.values(),Fraction()).denominator],max_load=[max(L.values(),default=Fraction()).numerator,max(L.values(),default=Fraction()).denominator],average_load_per_all_actual_inversions=float(sum(L.values(),Fraction())/W) if W else 0,top=[dict(sample=k[0],i=k[1],j=k[2],load=[v.numerator,v.denominator]) for k,v in top]))
 Path('scratch-agent-oct27-joint-geometry-coupled-inverse-load-audit.json').write_text(json.dumps(dict(scope='Root exact fractional identity independently checked at true finite raw checkpoints. No all-size load bound claimed.',rows=rows),indent=2),encoding='utf-8')
 print(json.dumps(rows))
if __name__=='__main__':main()
