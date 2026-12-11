"""Exact simultaneous sliding-load majorization for actual matching passes."""
from fractions import Fraction
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
_spec=spec_from_file_location('general_chip',Path(__file__).with_name('scratch-route-word-selection-general-chip-diffusion.py'));_m=module_from_spec(_spec);_spec.loader.exec_module(_m)

def loads(z,L):
 q=len(z)
 if not 1<=L<=q:raise ValueError('window length in1..q')
 return tuple(sum(z[(r-j)%q] for j in range(L)) for r in range(q))

def sliding_diffusion(a,g,L,b=1):
 d=_m.binary_pass(a,g,b);q=len(a);s=g%q;e=d['underload'];w=loads(d['before'],L);wp=loads(d['after'],L)
 al=tuple(_m.secant(e[r],e[(r-L)%q]) for r in range(q))
 D=[[Fraction(0) for _ in range(q)] for _ in range(q)]
 for r in range(q):
  assert e[r]-e[(r-L)%q]==w[(r-s)%q]-w[r]
  assert al[r]+al[(r+s)%q]<=1
  D[r][r]+=1-al[r]-al[(r+s)%q]
  D[r][(r-s)%q]+=al[r];D[r][(r+s)%q]+=al[(r+s)%q]
 assert all(x>=0 for row in D for x in row)
 assert all(sum(row)==1 for row in D)
 assert all(D[i][j]==D[j][i] for i in range(q) for j in range(q))
 assert tuple(sum(D[r][j]*w[j] for j in range(q)) for r in range(q))==wp
 return dict(before=w,after=wp,matrix=D,binary=d)
