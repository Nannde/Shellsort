"""Literal finite ordinary validation of wholeword near-order rounding."""
from random import Random
from math import ceil,log

def passed(x,g):
 x=list(x);W=S=0
 for i in range(g,len(x)):
  v=x[i];j=i
  while j>=g and x[j-g]>v:
   W+=1;S+=x[j-g]-v;x[j]=x[j-g];j-=g
  x[j]=v
 return x,W,S
def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))
def D(x,y):return sum(abs(a-b) for a,b in zip(x,y))
def word(q,n):
 out=set();a=1
 while a<q*(q-1):
  g=a
  while g<q*(q-1):
   if q<=g<n:out.add(g)
   g*=3
  a*=2
 return sorted(out,reverse=True)
rng=Random(17102026);passes=histories=0
for n in [9,14,21,34,55]:
 for q in [4,8,16]:
  for tr in range(30):
   x=list(range(n));rng.shuffle(x);x=passed(passed(x,q)[0],q+1)[0]
   for d in [2,4]:
    if d>q:continue
    y,wd,sd=passed(x,d);defect=D(x,y);assert defect<=2*sd
    xx=x[:];yy=y[:];wx=wy=0;ww=word(q,n)
    for g in ww:
     assert all(held(xx,k*g) and held(yy,k*g) for k in [2,3])
     xp,a,_=passed(xx,g);yp,b,_=passed(yy,g)
     assert D(xp,yp)<=D(xx,yy)
     assert abs(a-b)<=2*D(xx,yy)
     wx+=a;wy+=b;xx=xp;yy=yp;passes+=1
    r=0 if d==2 else d.bit_length()-1
    R=0 if d==2 else r*ceil(log(d-1,3))/2
    assert wy<=n*R
    assert wx<=n*R+2*len(ww)*defect
    histories+=1
print(dict(ordinary_histories=histories,actual_complete_pass_pairs=passes,scope='new literal finite implementation checks; all-size theorem is the uncrossing proof'))
