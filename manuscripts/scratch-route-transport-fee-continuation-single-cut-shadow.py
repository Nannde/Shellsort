"""One genuine q-periodic completion of each actual marked numerical-rank edge."""
from itertools import permutations
from fractions import Fraction
from math import gcd
from pathlib import Path

def at(w,i):
 k,r=divmod(i,len(w));return w[r]+k*len(w)
def shadow(x,q,rank,gens):
 n=len(x);p=[]
 for r in range(q):
  pos=r
  while at(x,pos)<rank:pos+=q
  while at(x,pos-q)>=rank:pos-=q
  p.append(pos)
 marker=x.index(rank)%q
 # The actual named rank may have a lift; this is the first-HIGH frontier on its runner.
 assert p[marker]==x.index(rank)
 edges=[[] for _ in p];indeg=[0]*q
 for r in range(q):
  for g in gens:
   target=(r+g)%q;k=(p[r]+g-p[target])//q
   assert p[r]+g==p[target]+k*q and k>=0
   if k==0:edges[r].append(target);indeg[target]+=1
 assert indeg[marker]==0
 sigma=[None]*q;ready=[marker]+[r for r in range(q) if indeg[r]==0 and r!=marker]
 for value in range(q):
  r=ready.pop(0);sigma[r]=value
  for t in edges[r]:
   indeg[t]-=1
   if not indeg[t]:ready.append(t)
 y=[None]*q
 for r in range(q):y[r]=sigma[r]-(p[r]//q)*q
 assert all(at(y,i)<at(y,i+g) for g in gens for i in range(q))
 assert at(y,p[marker])==0
 return y,p[marker]

def pass_finite(x,g):
 y=list(x);left=[0]*len(x);positions=list(range(len(x)))
 for i in range(g,len(x)):
  v=y[i];j=i
  while j>=g and y[j-g]>v:y[j]=y[j-g];left[v]+=1;j-=g
  y[j]=v
 return y,left

def pass_affine(w,g,keypos):
 q=len(w);d=gcd(q,g);k=q//d;P=k*g;U=[0]*q;D=[0]*q
 for i in range(q):
  for a in range(1,k):
   j=i+a*g;span=w[i]-at(w,j)
   if span>0:
    count=(span+P-1)//P;U[i]+=count;D[j%q]+=count
 out=[None]*q
 for i in range(q):
  dest=i+g*(U[i]-D[i]);r=dest%q
  assert out[r] is None;out[r]=w[i]-(dest//q)*q
 # U counts inversions assigned to LARGER endpoint; D is smaller endpoint successful moves.
 rr=keypos%q;newpos=keypos+g*(U[rr]-D[rr]);return out,newpos,D[rr]

cases=passes=0
for n in range(3,8):
 for q in range(2,n):
  gens=[q,q+1]
  for x in permutations(range(n)):
   if not all(x[i]<x[i+g] for g in gens for i in range(max(0,n-g))):continue
   ww=[n-1,1,n-2,2,1]
   for rank in range(n):
    y,pos=shadow(x,q,rank,gens);xx=list(x)
    for g in ww:
     xx,left=pass_finite(xx,g);y,pos,fee=pass_affine(y,g,pos)
     assert fee==left[rank] and pos==xx.index(rank)
     assert at(y,pos)==0
     passes+=1
    cases+=1
print(dict(actual_ordinary_marked_histories=cases,arbitrary_complete_passes=passes,scope='new exact wholeword single-cut periodic completion checks'))
