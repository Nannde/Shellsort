"""Exact rational probes for a word-independent weighted low-fee partition."""
from fractions import Fraction
import json

def profile(M,w):
 out=[]
 for e in range(M+1):
  s=e;a=0
  for q in w:
   d=(s+q//2)//q;a+=d;s=abs(s-q*d)
  out.append(a)
 return out

def main():
 t=Fraction(1,2)
 for M in range(1,19):
  gaps=list(range(3,2*M,2));best=Fraction(-1);arg=None;bestA=None
  for mask in range(1<<len(gaps)):
   w=tuple(q for i,q in reversed(list(enumerate(gaps))) if mask>>i&1)+(1,)
   A=profile(M,w);z=1+2*sum(t**a for a in A[1:])
   if z>best:best,arg,bestA=z,w,A
  p=1;word=[]
  while p<2*M+1:word.append(p);p*=3
  B=profile(M,tuple(reversed(word)));z3=1+2*sum(t**a for a in B[1:])
  print(json.dumps(dict(M=M,max_partition=str(best),pure3=str(z3),pure3_extremal=best==z3,word=arg,profile=bestA)),flush=True)
if __name__=='__main__':main()
