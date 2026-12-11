"""True physical even/odd chip restrictions and one common entropy budget."""
from math import log
from random import Random

def chips(a,b):
 return tuple([b+1+a[-1]-a[0]]+[b+a[r-1]-a[r]for r in range(1,len(a))])

def energy(z):
 d=len(z);M=sum(z)
 return d/M*sum(x*log(d*x/M)for x in z if x)

def children(z):
 d=len(z)
 if d%2:raise ValueError('even runner count required')
 return (tuple(z[(2*s-1)%d]+z[2*s]for s in range(d//2)),
         tuple(z[2*s]+z[(2*s+1)%d]for s in range(d//2)))

def defect(z):
 d=len(z);M=sum(z);v=0.
 for r,x in enumerate(z):
  y=z[(r+1)%d];s=x+y
  if x:v+=x*log(2*x/s)
  if y:v+=y*log(2*y/s)
 return d/(2*M)*v

if __name__=='__main__':
 rng=Random(261017);n=0
 for d in range(2,66,2):
  for b in(1,2,3,8):
   for _ in range(50):
    z=[0]*d
    for j in range(b*d+1):z[rng.randrange(d)]+=1
    a=[0]
    for r in range(1,d):a.append(a[-1]+b-z[r])
    assert chips(a,b)==tuple(z)
    ev,od=children(z)
    assert chips(a[::2],2*b)==ev and chips(a[1::2],2*b)==od
    gap=energy(z)-energy(ev)-energy(od)
    assert gap>=-1e-10 and abs(gap-defect(z))<=1e-9
    n+=1
 print(dict(actual_restrictions_checked=n,scope='exact integer chips plus floating entropy identity; analytic Jensen proof in note'))
