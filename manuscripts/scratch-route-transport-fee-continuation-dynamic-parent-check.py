"""Independent actual dynamic good-parent / common-frontier tests.
No old verifier imports. All binary passes and named actions replayed.
"""
from random import Random
from math import log2
import numpy as np

def state(q,rng):
 z=np.zeros(q,dtype=np.int64)
 for _ in range(q+1):z[rng.randrange(q)]+=1
 a=np.zeros(q,dtype=np.int64)
 a[1:]=np.cumsum(1-z[1:]);assert z[0]==2+a[-1]
 return a,z

def held(a,g):
 q=len(a);t,s=divmod(g,q)
 return np.all(a-np.roll(a,s)-t-(np.arange(q)<s)<=0)

def low(a,c):
 q=len(a);r=c%q
 return c<r+q*int(a[r])

def check(q,rng):
 a,z=state(q,rng);ids=np.arange(q);r=int(rng.choice(np.flatnonzero(z)))
 p0=r+q*int(a[r]);sumP=sum(int(i+q*a[i]) for i in ids)
 pending=[g for g in range(q,q*(q-1)) if g//q<g%q]
 w=np.array([r*(q+1)for r in range(q)],dtype=np.int64)
 events=[];segments=[];record=[];steps=0
 while pending:
  legal=[g for g in pending if 2*g>=w[2*g%q] and 3*g>=w[3*g%q]]
  assert legal;g=rng.choice(legal);pending.remove(g)
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0)
  L=e[r]>=0;R=e[(r+s)%q]>0;assert not(L and R)
  p=r+q*int(a[r]);parent=p-2*g
  if L:assert low(a,parent)
  # End no-right segment immediately before the right event.
  if R:
   segments.append((a.copy(),record));record=[]
  if L:record.append((g,p,parent))
  for j in ids:
   P=int(j+q*a[j]);assert abs(2*(q*P-sumP))<=q*(q*q-1)
  if L:r=(r-s)%q
  elif R:r=(r+s)%q
  a=a-u+np.roll(u,-s);assert sum(int(i+q*a[i])for i in ids)==sumP
  assert (1+np.roll(a,1)-a+np.array([1]+[0]*(q-1)))[r]>0
  w=np.minimum(w,g+np.roll(w,s));steps+=1
 segments.append((a.copy(),record));goodn=badn=0
 for last,rec in segments:
  if not rec:continue
  good=[g for g,p,c in rec if low(last,c)]
  subset={0}
  for g in good:
   shifted={x+g for x in subset};assert not(subset&shifted);subset|=shifted
  assert len(subset)==2**len(good)
  assert sum(g for g,p,c in rec)<=q*q-1
  assert len(good)<=int(log2(q*q))
  seen={}
  for g,p,c in rec:
   if c in seen:assert 2*g<=seen[c]
   seen[c]=g
  goodn+=len(good);badn+=len(rec)-len(good)
 return steps,len(segments),goodn,badn

def washed_counter():
 q=16;a=np.array([6,6,7,0,1,2,2,1,2,1,2,3,4,3,4,5],dtype=np.int64)
 r=0;ids=np.arange(q);rec=[];positions=[96]
 for g in(37,19,18):
  assert held(a,17)
  aa=a.copy();aa[r]+=1;assert held(aa,17)
  for h in(2*g,3*g):assert held(a,h)and held(aa,h)
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);u=np.maximum(e,0)
  assert e[r]>=0 and e[(r+s)%q]<=0
  p=r+q*int(a[r]);rec.append((g,p,p-2*g));r=(r-s)%q;a=a-u+np.roll(u,-s)
  positions.append(r+q*int(a[r]))
 assert positions==[96,59,40,22]
 assert not low(a,rec[0][2]) and low(a,rec[1][2])and low(a,rec[2][2])
 assert rec[0][0]==rec[1][0]+rec[2][0]
 return dict(positions=positions,first_parent=rec[0][2],good=2,bad=1)

if __name__=='__main__':
 print(dict(explicit_washed_parent=washed_counter()))
 rng=Random(171042);total=np.zeros(4,dtype=np.int64)
 for q in range(2,20):
  for _ in range(80):total+=check(q,rng)
 print(dict(histories=18*80,passes=int(total[0]),no_right_segments=int(total[1]),good_left=int(total[2]),washed_parent_left=int(total[3])))
