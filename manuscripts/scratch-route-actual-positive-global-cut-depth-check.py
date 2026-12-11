"""Fresh literal histories for the global-cut harmonic ledger GD1--4."""
from random import Random
from fractions import Fraction

def literal(a,word):
 out=a[:];events=[]
 for g in word:
  for j in range(g,len(a)):
   k=j
   while k>=g and out[k]<out[k-g]:
    i=k-g;A=out[i];B=out[k]
    events.append((out[:],i,k,A,B));out[i],out[k]=B,A;k=i
 return out,events

def h(a,p,A):return sum(x>A for x in a[:p+1])
def H(t):return sum((Fraction(1,i) for i in range(1,t+1)),Fraction())
rng=Random(301018);hist=cuts=exchanges=0
for n in [2,3,4,5,6,8,12,20,40]:
 for trial in range(240):
  a=list(range(n));rng.shuffle(a);word=[rng.randrange(1,n) for _ in range(rng.randrange(1,15))]
  final,es=literal(a,word);hist+=1;exchanges+=len(es)
  for p in range(n-1):
   last={};weight=Fraction();shallow=[0]*n
   for before,i,j,A,B in es:
    if i<=p<j:
     d=h(before,p,A)
     assert A not in last or d<last[A]
     last[A]=d;weight+=Fraction(1,d+1)
     c=sum(x<B for x in before[p+1:])
     for k in range(1,n):shallow[k]+=min(d,c)<k
   initial_phi=sum((H(h(a,p,A)+1) for A in range(n)),Fraction())
   final_phi=sum((H(h(final,p,A)+1) for A in range(n)),Fraction())
   reserve=sum((Fraction(1,h(final,p,A)+1) for A in final[p+1:]),Fraction())
   assert weight<=initial_phi-final_phi+reserve
   assert all(shallow[k]<=2*n*k for k in range(1,n))
   cuts+=1
print(dict(histories=hist,cuts=cuts,successful_exchanges=exchanges,all_passed=True))
