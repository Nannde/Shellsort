"""Actual numerical histories probing ambient plus initial rank mixing."""
import random
from math import log

def gray(n):
 if n==1:return [0]
 a=gray(n//2);return [2*x for x in a]+[2*x+1 for x in a[::-1]]
def run(a):
 a=a[:];m=len(a)//2;w=0
 for g in gray(m):
  for i in range(m):
   j=m+(i+g+1)%m
   if a[i]>a[j]:a[i],a[j]=a[j],a[i];w+=1
 return w
def psi(L,R):return sum(1/(a-b) for a in L for b in R if a>b)
def main():
 rng=random.Random(1919202619)
 for m in (8,16,32,64):
  for pattern in ('allreverse','twoend','fewruns','alternating'):
   if pattern=='allreverse':L=list(range(m,2*m))
   elif pattern=='twoend':L=list(range(m//2))+list(range(3*m//2,2*m))
   elif pattern=='fewruns':L=[i for i in range(2*m) if (i//(m//4))%2]
   else:L=list(range(1,2*m,2))
   R=[i for i in range(2*m) if i not in set(L)];p=psi(L,R)
   rng.shuffle(L);rng.shuffle(R);a=L+R;w=run(a)
   for t in range(10000):
    half=rng.randrange(2)*m;i,j=rng.sample(range(m),2);i+=half;j+=half
    a[i],a[j]=a[j],a[i];z=run(a)
    if z>=w:w=z
    else:a[i],a[j]=a[j],a[i]
   print(m,pattern,w,p,w/(m+p),a,flush=True)
if __name__=='__main__':main()
