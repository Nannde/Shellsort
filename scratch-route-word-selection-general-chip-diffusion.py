"""Actual chip diffusion with anchor b*q+1, compatible parity coarsening."""
from fractions import Fraction
from scratch_root_anchored_rank_transfer import _ideal

def chips(a,b=1):
 return (b+1+a[-1]-a[0],)+tuple(b+a[r-1]-a[r] for r in range(1,len(a)))

def secant(x,y):
 if x==y:return Fraction(int(x>0)) if x else Fraction(1,2)
 return Fraction(max(0,x)-max(0,y),x-y)

def binary_pass(a,g,b=1):
 a=tuple(a);q=len(a);t,s=divmod(g,q)
 if b<1 or not _ideal(a,(q,b*q+1,2*g,3*g)):raise ValueError('retained q,bq+1,2g,3g required')
 z=chips(a,b);assert min(z)>=0 and sum(z)==b*q+1
 e=tuple(a[r]-a[(r-s)%q]-t-int(r<s) for r in range(q))
 assert all(e[r]==b*s-t-sum(z[(r-j)%q] for j in range(s)) for r in range(q))
 u=tuple(max(0,x) for x in e);ap=tuple(a[r]-u[r]+u[(r+s)%q] for r in range(q))
 al=tuple(secant(e[r],e[(r-1)%q]) for r in range(q))
 D=[[Fraction(0) for _ in range(q)] for _ in range(q)]
 for r in range(q):
  assert al[r]+al[(r+s)%q]<=1
  D[r][r]+=1-al[r]-al[(r+s)%q]
  D[r][(r-s)%q]+=al[r];D[r][(r+s)%q]+=al[(r+s)%q]
 zp=chips(ap,b)
 assert all(x>=0 for row in D for x in row)
 assert all(sum(row)==1 for row in D)
 assert all(D[i][j]==D[j][i] for i in range(q) for j in range(q))
 assert tuple(sum(D[r][j]*z[j] for j in range(q)) for r in range(q))==zp
 return dict(output=ap,before=z,after=zp,matrix=D,underload=e)

def coarsen(a,b=1):
 if len(a)%2:raise ValueError('even modulus')
 q=len(a);Q=q//2;z=chips(a,b)
 even=a[::2];odd=a[1::2]
 ze=chips(even,2*b);zo=chips(odd,2*b)
 assert ze==tuple(z[(2*j-1)%q]+z[2*j] for j in range(Q))
 assert zo==tuple(z[2*j]+z[(2*j+1)%q] for j in range(Q))
 assert sum(ze)==sum(zo)==sum(z)==b*q+1
 return even,odd
