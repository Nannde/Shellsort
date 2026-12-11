"""Exact symmetric stochastic chip diffusion for matching insertion passes."""
from fractions import Fraction
from scratch_root_anchored_rank_transfer import _ideal

def chips(a):
 return (2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,len(a)))

def relu_secant(x,y):
 if x==y:return Fraction(1 if x>0 else 0) if x else Fraction(1,2)
 return Fraction(max(x,0)-max(y,0),x-y)

def diffusion(a,g):
 a=tuple(a);q=len(a);t,s=divmod(g,q)
 if not _ideal(a,(q,q+1,2*g,3*g)):raise ValueError('held q,q+1,2g,3g required')
 e=tuple(a[r]-a[(r-s)%q]-t-int(r<s) for r in range(q))
 u=tuple(max(x,0) for x in e)
 alpha=tuple(relu_secant(e[r],e[(r-1)%q]) for r in range(q))
 b=tuple(a[r]-u[r]+u[(r+s)%q] for r in range(q))
 D=[[Fraction(0) for _ in range(q)] for _ in range(q)]
 for r in range(q):
  assert e[r]+e[(r+s)%q]<=0
  assert alpha[r]+alpha[(r+s)%q]<=1
  D[r][r]+=1-alpha[r]-alpha[(r+s)%q]
  D[r][(r-s)%q]+=alpha[r]
  D[r][(r+s)%q]+=alpha[(r+s)%q]
 z=chips(a);zp=chips(b)
 assert all(x>=0 for row in D for x in row)
 assert all(sum(row)==1 for row in D)
 assert all(sum(D[r][j] for r in range(q))==1 for j in range(q))
 assert all(D[i][j]==D[j][i] for i in range(q) for j in range(q))
 assert tuple(sum(D[r][j]*z[j] for j in range(q)) for r in range(q))==zp
 return dict(before=z,after=zp,matrix=D,alpha=alpha,underload=e,output=b)
