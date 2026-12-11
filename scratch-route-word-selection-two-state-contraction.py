"""Exact two-state contraction of actual matching q-count maps."""
from fractions import Fraction
from scratch_root_anchored_rank_transfer import _ideal

def underload(a,g):
 q=len(a);t,s=divmod(g,q)
 return tuple(a[r]-a[(r-s)%q]-t-int(r<s) for r in range(q))

def count_map(a,g):
 q=len(a);s=g%q;e=underload(a,g);u=tuple(max(0,x) for x in e)
 return tuple(a[r]-u[r]+u[(r+s)%q] for r in range(q))

def contraction(a,b,g):
 a=tuple(a);b=tuple(b);q=len(a);s=g%q
 if len(b)!=q or not (_ideal(a,(q,2*g,3*g)) and _ideal(b,(q,2*g,3*g))):raise ValueError('common retained parents required')
 ea,eb=underload(a,g),underload(b,g);cuts={Fraction(0),Fraction(1)}
 for x,y in zip(ea,eb):
  if x!=y:
   t=Fraction(-x,y-x)
   if 0<t<1:cuts.add(t)
 cuts=sorted(cuts);D=[[Fraction(0) for _ in range(q)] for _ in range(q)];pieces=[]
 for lo,hi in zip(cuts,cuts[1:]):
  mid=(lo+hi)/2;perm=list(range(q));used=set()
  for r in range(q):
   er=ea[r]+mid*(eb[r]-ea[r])
   if er>0:
    k=(r-s)%q;assert r not in used and k not in used and r!=k
    used.update((r,k));perm[r],perm[k]=perm[k],perm[r]
  for r in range(q):D[r][perm[r]]+=hi-lo
  pieces.append((lo,hi,tuple(perm)))
 d=tuple(b[i]-a[i] for i in range(q));ap,bp=count_map(a,g),count_map(b,g);dp=tuple(bp[i]-ap[i] for i in range(q))
 assert all(sum(row)==1 for row in D)
 assert all(sum(D[r][j] for r in range(q))==1 for j in range(q))
 assert tuple(sum(D[r][j]*d[j] for j in range(q)) for r in range(q))==dp
 return dict(before=d,after=dp,matrix=D,pieces=pieces)
