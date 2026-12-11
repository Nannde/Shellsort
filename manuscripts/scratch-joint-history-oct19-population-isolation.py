"""Literal all-size construction; no imported project verifier or optimizer."""
from fractions import Fraction

def gray(n):
 if n==1:return [0]
 a=gray(n//2);return [2*x for x in a]+[2*x+1 for x in a[::-1]]

def forward_hard(m):
 """Aligned differences gray(m), two numerical-separated first children."""
 if m==1:return [1],[0]
 q=m//2;L,R=forward_hard(q);A=[0]*m;B=[0]*m
 for i in range(q):
  A[2*i]=L[i];B[2*i]=R[i]
  A[2*i+1]=2*q+L[i];B[2*i+1]=2*q+R[i]
 return A,B

def reverse_hard(m):
 """Aligned differences reverse(gray(m)); true early children use gray(q)."""
 if m==1:return [1],[0]
 q=m//2;L,R=forward_hard(q);A=[0]*m;B=[0]*m
 for i in range(q):
  A[2*i]=L[i];B[2*i+1]=R[i]
  A[2*i+1]=2*q+L[i];B[2*((i+1)%q)]=2*q+R[i]
 return A,B

def population_isolation(q):
 """Canonical parent shifts 1+gray(2q), one reverse-Gray late bank."""
 m=2*q;L,R=reverse_hard(q);A=[0]*m;B=[0]*m
 for i in range(q):
  A[2*i]=i
  A[2*i+1]=3*q+i
  # first round shift 1 sends source 2i+1 to sink 2(i+1).
  B[2*((i+1)%q)]=q+L[i]
  # Late even parent shifts are 2+2*reverse(gray(q)).
  B[2*((i+1)%q)+1]=q+R[i]
 return A,B

def literal(L,R,shifts):
 L=L[:];R=R[:];m=len(L);W=0;rounds=[]
 for c in shifts:
  count=0
  for i in range(m):
   j=(i+c)%m
   if L[i]>R[j]:L[i],R[j]=R[j],L[i];W+=1;count+=1
  rounds.append(count)
 assert max(L)<min(R)
 return W,rounds

def main():
 for q in (1,2,4,8,16,32,64,128,256):
  for family,order in ((forward_hard,gray(q)),(reverse_hard,gray(q)[::-1])):
   L,R=family(q);w,_=literal(L,R,order)
   expected=q*(q.bit_length()+1)//2
   assert w==expected,(q,family.__name__,w,expected)
  L,R=population_isolation(q);m=2*q
  assert sorted(L)==list(range(q))+list(range(3*q,4*q))
  assert sorted(R)==list(range(q,3*q))
  w,rs=literal(L,R,[(g+1)%m for g in gray(m)])
  assert rs[0]==q and sum(rs[:q])==q
  expected=q+q*(q.bit_length()+1)//2
  assert w==expected
  # The initial rank-mixing inventory is independent of physical orders.
  p=sum((Fraction(1,a-b) for a in range(3*q,4*q)
                           for b in range(q,3*q)),Fraction())
  assert p<3*q  # diagonal multiplicity <= min(distance,q).
  print(dict(q=q,parent_m=m,W=w,Psi=float(p),ratio=w/(m+float(p)),
             early=q,late=w-q),flush=True)

if __name__=='__main__':main()
