"""Search fresh paid fundamental words by a discounted future eligibility bill."""
from math import ceil,log2

def candidates(w,q):
 for r in range(1,q):
  low=max((w[2*r%q]+1)//2,(w[3*r%q]+2)//3,r)
  g=r+q*max(0,(low-r+q-1)//q)
  if g<w[r]:yield g

def update(w,g,q):return [min(w[r],g+w[(r-g)%q]) for r in range(q)]

def solve(J,budget,mode):
 q=2**J;w=[r*(q+1) for r in range(q)];word=[];record=[]
 for _ in range(budget):
  C=max(w)-q+1
  if C<=q**1.35:break
  best=None
  for g in candidates(w,q):
   nw=update(w,g,q); nc=max(nw)-q+1
   # Temperature profile of true future parent eligibility, not all residues equal.
   future=sorted(candidates(nw,q))
   futurecost=sum(future[:min(J,len(future))])
   lo=sum(min(v,4*q) for v in nw)
   score=(lo,nc,futurecost,g) if mode==0 else (futurecost,lo,nc,g)
   if best is None or score<best[0]:best=(score,g,nw)
  if best is None:break
  _,g,w=best;word.append(g);record.append(max(w)-q+1)
 return word,record
if __name__=='__main__':
 for J in range(5,10):
  for mode in (0,1):
   word,c=solve(J,ceil(2*J*J/log2(J+2)),mode)
   print(dict(J=J,mode=mode,passes=len(word),conductor=c[-1],ratio=len(word)/J**2,word=word),flush=True)
