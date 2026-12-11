"""Exact one-jump affine coordinate calculus for compressed hole Gray.

No actual-move upper is asserted. Child views retain the jump and parity
offset explicitly; in particular Gray index bits are not physical gap bits.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class View:
 size:int
 offset:int
 stride:int=1
 jump:int=0
 cut:int=0

 def at(self,i):
  if not 0<=i<self.size:raise IndexError(i)
  return self.offset+self.stride*i+self.jump*(i>=self.cut)

 def child(self,parity):
  if parity not in(0,1):raise ValueError('parity must be zero or one')
  size=(self.size+1-parity)//2
  cut=max(0,min(size,(self.cut+1-parity)//2))
  return View(size,self.offset+self.stride*parity,2*self.stride,self.jump,cut)

 def order(self,reverse=False):
  if self.size<=1:return tuple(self.at(i)for i in range(self.size))
  even=self.child(0).order();odd=self.child(1).order(reverse=True)
  ans=even+odd
  return ans[::-1]if reverse else ans

def basis(q,H):
 T,s=divmod(H,q)
 i1=range(max(H,T*q+T+1),(T+1)*q)
 i2=range((T+1)*q+T+2,H+q)
 n1=len(i1);n2=len(i2)
 if not n1:return View(n2,i2.start)
 return View(n1+n2,i1.start,jump=T+2 if n2 else 0,cut=n1)

if __name__=='__main__':
 from importlib.util import spec_from_file_location,module_from_spec
 s=spec_from_file_location('G','scratch-route-global-word-continuation-gray-word.py');G=module_from_spec(s);s.loader.exec_module(G)
 cases=0
 for q in range(3,70):
  for H in range(q,q*(q-1)):
   b=[g for g in range(H,H+q)if g//q<g%q];v=basis(q,H)
   assert [v.at(i)for i in range(v.size)]==b
   expected=tuple(b[i]for i in G.reflected_indices(len(b)))
   assert v.order()==expected
   for parity in(0,1):
    child=v.child(parity)
    assert [child.at(i)for i in range(child.size)]==b[parity::2]
   cases+=1
 print(dict(exact_windows=cases,scope='one-jump affine reflected recursion; no move-cost inference'))
