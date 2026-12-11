"""Fresh actual fullpass checks; no imports of old kernels/verifiers."""
from random import Random
from itertools import permutations

def held(x,g):return all(x[i]<x[i+g]for i in range(len(x)-g))
def sortgap(x,g):
 y=list(x);W=0
 for i in range(g,len(y)):
  a=y[i];j=i
  while j>=g and y[j-g]>a:y[j]=y[j-g];j-=g;W+=1
  y[j]=a
 return y,W

def test(x,g,R):
 y,w=sortgap(x,g);n=len(x);pos=[None]*n
 for p,v in enumerate(y):pos[v]=p
 packets=0;inversions=0;unit=0
 for i,a in enumerate(x):
  alpha=sum(x[j]>a for j in range(i-g,-1,-g))
  beta=sum(x[j]<a for j in range(i+g,n,g))
  if held(x,2*g):
   assert alpha*beta==0 and pos[a]-i==g*(beta-alpha)
  for k in range(i+g,n,g):
   b=x[k]
   if a<=b:continue
   inversions+=1;delta=a-b;P,Q=pos[a],pos[b]
   assert P>Q and(P-Q)%g==0 and 1<=(P-Q)//g<=delta
   if delta*R>=g:continue
   j=next(j for j in range(1,delta+1)if y[Q+j*R]>a)
   assert Q+j*R<P and y[Q+j*R]>y[P]and P-Q-j*R>0
   packets+=1
   if delta==1:assert P-Q-j*R==g-R;unit+=1
 assert inversions==w
 A=[r for r in range(1,g)if held(x,r)]
 U=sum(x[i]==x[j]+1 for i in range(n)for j in range(i+g,n,g))
 D=H0=H1=0
 for r in A:
  h=g-r
  for p in range(n-h):
   d=y[p]-y[p+h];D+=d>0;H0+=max(0,d);H1+=max(0,d-1)
 k=len(A)
 assert k*U<=D and k*(k+1)*U<=2*H0 and k*(k-1)*U<=2*H1
 return packets,unit

if __name__=='__main__':
 rng=Random(452186);histories=packets=unit=0
 for n in range(2,8):
  for x in permutations(range(n)):
   for R in range(1,n):
    if not held(x,R):continue
    for g in range(R+1,n):
     a,b=test(x,g,R);packets+=a;unit+=b;histories+=1
 for n in (12,25,50):
  for _ in range(200):
   R=rng.randrange(1,n);x,_=sortgap(rng.sample(range(n),n),R)
   for g in range(R+1,n):
    a,b=test(x,g,R);packets+=a;unit+=b;histories+=1
 print(dict(histories=histories,smallspan_packets=packets,adjacent_rank_packets=unit,status='pass'))
