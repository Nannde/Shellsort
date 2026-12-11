"""Independent exact pure-phase dissociation and actual marker-fee checks."""
from random import Random
from itertools import combinations
from math import log2

def chips(a):return [2+a[-1]-a[0]]+[1+a[r-1]-a[r] for r in range(1,len(a))]
def under(a,g):
 q=len(a);t,s=divmod(g,q);return [a[r]-a[(r-s)%q]-t-int(r<s) for r in range(q)]
def held(a,g):return max(under(a,g))<=0
def raw(a,r):return [v+int(j==r) for j,v in enumerate(a)]
def parts(n,k):
 if k==1:yield(n,);return
 for i in range(n+1):
  for a in parts(n-i,k-1):yield(i,)+a
rng=Random(101744);cases=events=collisions=0;largest=0
for q in range(2,9):
 sources=parts(q+1,q) if q<=6 else (tuple(rng.choices(range(1),k=0)) for _ in [])
 if q>6:
  zz=[]
  for trial in range(200):
   z=[0]*q
   for _ in range(q+1):z[rng.randrange(q)]+=1
   zz.append(z)
  sources=zz
 for z in sources:
  a=[0]
  for r in range(1,q):a.append(a[-1]+1-z[r])
  assert chips(a)==list(z)
  baseg=[g for g in range(1,q*q+2) if held(a,g)]
  for r0 in range(q):
   if z[r0]<1:continue
   r=r0;p=r+q*a[r];start=p;chosen=[]
   for step in range(60):
    eligible=[g for g in baseg if held(raw(a,r),2*g) and held(raw(a,r),3*g)]
    g=rng.choice(eligible);e=under(a,g);assert max(e)<=0
    if e[r]==0:
     chosen.append(g);p-=g;r=(r-g)%q;assert p==r+q*a[r]
    assert held(raw(a,r),g)
   T=sum(chosen);assert T==start-p<=q*q-1
   sums={0}
   for g in chosen:
    added={v+g for v in sums};assert not sums&added;sums|=added
   assert len(sums)==1<<len(chosen)
   assert len(chosen)<=int(log2(T+1))
   for i,g in enumerate(chosen):
    H=sum(chosen[i+1:])
    assert H!=g
    if H-g>0:assert not held(a,H-g)
   largest=max(largest,len(chosen));events+=len(chosen);cases+=1
print(dict(exact_actual_histories=cases,successful_zero_flow_marker_events=events,max_found_events=largest,scope='new finite checks of analytic all-word dissociation theorem'))
