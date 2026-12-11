"""Fresh finite SC1--4 checks; no frozen registration code."""
from random import Random
from fractions import Fraction
rng=Random(311018)
hist=assigned=0
for n in [4,8,16,32,64]:
 for trial in range(120):
  a=list(range(n))
  width=rng.randrange(1,n+1)
  for s in range(0,n,width):
   block=a[s:s+width];rng.shuffle(block);a[s:s+width]=block
  C=1+max((j-i for i in range(n) for j in range(i+1,n) if a[i]>a[j]),default=0)
  G=rng.randrange(1,max(2,C+1));cuts=list(range(G-1,n-1,G));records={p:[] for p in cuts}
  for g in [rng.randrange(1,n) for _ in range(15)]:
   for j in range(g,n):
    z=j
    while z>=g and a[z]<a[z-g]:
     i=z-g;A=a[i];B=a[z]
     assert abs(i-A)<C and abs(z-B)<C
     if g>=G:
      p=((i+1+G-1)//G)*G-1
      assert i<=p<z
      d=sum(x>A for x in a[:p+1]);c=sum(x<B for x in a[p+1:])
      records[p].append((A,B,d,c));assigned+=1
      assert p-C+2<=A<=p+C-1 and p-C+2<=B<=p+C-1
      assert d<=2*C-3 and c<=2*C-3
     a[i],a[z]=B,A;z=i
  assert all(abs(i-A)<C for i,A in enumerate(a))
  for p,evs in records.items():
   for k in range(1,C+1):
    assert sum(min(d,c)<k for A,B,d,c in evs)<=4*(C-1)*k
   total=sum((Fraction(1,d+1) for A,B,d,c in evs),Fraction())
   H=sum((Fraction(1,k) for k in range(1,2*C-1)),Fraction())
   assert total<=2*(C-1)*H
  hist+=1
print(dict(histories=hist,assigned_successes=assigned,all_passed=True))
