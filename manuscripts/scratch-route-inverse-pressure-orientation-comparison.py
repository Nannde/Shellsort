from itertools import permutations
from random import Random

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
def run(p,mode):
 n=len(p);m=n//2;x=list(p);w=0
 D=gray(n)
 if mode=='reverse':D=D[::-1]
 elif mode=='asc':D=range(n)
 for d in D:
  for i in range(m):
   j=i+d-(m-1)
   if 0<=j<m and x[i]>x[m+j]:x[i],x[m+j]=x[m+j],x[i];w+=1
 return w
for n in(4,8):
 wins={};maxdiff=(-999,None)
 for p in permutations(range(n)):
  a=run(p,'gray');b=run(p,'reverse');c=run(p,'asc');k=(a>b)-(a<b);wins[k]=wins.get(k,0)+1
  if a-c>maxdiff[0]:maxdiff=(a-c,p)
 print(n,wins,'gray_minus_asc_max',maxdiff)
