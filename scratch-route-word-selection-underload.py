"""Exact matching-pass cyclic underload dynamics on retained q-count states."""
from scratch_root_anchored_rank_transfer import _ideal

def chips(a):
 q=len(a)
 return (2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))

def underload_pass(a,r,g):
 a=tuple(a);q=len(a);t,s=divmod(g,q)
 if not 0<=r<q or g<1:raise ValueError("valid residue and positive gap")
 raw=tuple(x+int(i==r) for i,x in enumerate(a))
 if not (_ideal(a,(q,q+1,2*g,3*g)) and _ideal(raw,(q,q+1,2*g,3*g))):
  raise ValueError("q,q+1,2g,3g must be held by entry and marked extension")
 z=chips(a);e=[]
 for i in range(q):
  mass=sum(z[(i-j)%q] for j in range(s))
  value=s-t-mass
  assert value==a[i]-a[(i-s)%q]-t-int(i<s)
  e.append(value)
 u=tuple(max(0,v) for v in e)
 b=tuple(a[i]-u[i]+u[(i+s)%q] for i in range(q))
 left=int(e[r]>=0);right=int(e[(r+s)%q]>0)
 assert left+right<=1
 rr=(r-s*left+s*right)%q;pos=r+q*a[r]-g*left+g*right
 assert pos==rr+q*b[rr]
 common=min(b);normalized=tuple(v-common for v in b)
 return dict(state=normalized,residue=rr,moves=left,right=right,
             binary_swaps=sum(u),overflow=u,underload=tuple(e),normalization=common,
             signed_binary_derivative=left-right)
