from math import isqrt,log2,exp
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import json

def solve(N,beamwidth=96):
 mask=(1<<N)-1
 def closureadd(S,g):
  z=S;j=g
  while j<N:z=(z|z<<j)&mask;j*=2
  return z
 def tailadd(S,c):return S | (mask^((1<<min(c,N))-1))
 vmasks=[sum(1<<g for g in range(2**v,N,2**(v+1))) for v in range((N-1).bit_length())]
 @lru_cache(None)
 def var(S,c):
  # H capacitypower2 staysheld; selectminimalvaluations fromshadowS.
  H=2**((N-1).bit_length());aa=[]
  for v,vm in enumerate(vmasks):
   bb=S&vm;g=(bb&-bb).bit_length()-1 if bb else ((N//2**v)|1)*2**v
   aa.append(g)
  return min(Fraction((N*N-1),3),Fraction(sum(a*a-4**v for v,a in enumerate(aa)),4),Fraction((c-1)**2))
 def cr(V):
  r=isqrt(V.numerator//V.denominator)
  return r if r*r==V else r+1
 # Diagnostic Gaussian currency V is valid here: dyadicbasis,initialreverse,hardcap only. Floating tail fees are not rigorous exact certificates.
 initV=Fraction(N*N-1,3)
 beam={(1,N,initV):(Fraction(0),())}
 best=(Fraction(10**30),None)
 for depth in range(1,4*((N-1).bit_length())**2+1):
  nb={}
  for (S,c,V),(fee,path) in beam.items():
   if S>>1&1:
    if fee<best[0]:best=(fee,path)
    continue
   # Newactualgaps include all values for finiteN; heldgaps omitted.
   for g in range(1,N):
    if S>>g&1:continue
    U=sum(not(S>>z&1) for z in range(g,N,g))
    hold2=2*g>=N or bool(S>>(2*g)&1)
    gcost=min(Fraction(4*cr(V),g)+2,Fraction(U if hold2 else 2*U)+2)
    SS=closureadd(S,g);VV=min(V,var(SS,c));key=SS,c,VV
    cand=(fee+gcost,path+(('gap',g,str(gcost)),))
    if key not in nb or cand[0]<nb[key][0]:nb[key]=cand
   # Syntheticprojectionpurchases: actualword has NO operation here.
   for R in range(1,(c-1)//4+1):
    CC=4*R
    pcost=min(float(V/R),float(8*V/R)*exp(-R*R/(2*float(V))))
    SS=tailadd(S,CC);VV=min(V,var(SS,CC));key=SS,CC,VV
    cand=(fee+pcost,path+(('tail',R,str(pcost)),))
    if key not in nb or cand[0]<nb[key][0]:nb[key]=cand
  if not nb:break
  # Heuristic ranking only; no optimality claim.
  ranked=sorted(nb.items(),key=lambda kv:float(kv[1][0])+2*log2(float(kv[0][2])+2))
  beam=dict(ranked[:beamwidth])
  if best[1] is not None and min(float(v[0]) for v in beam.values())>=float(best[0]):break
 return dict(N=N,fee=float(best[0]),norm=float(best[0])/log2(N)**2,path=best[1])
rows=[]
for N in (16,32,64,128):
 rr=solve(N);rows.append(rr);print(json.dumps(rr),flush=True)
Path('scratch-agent-oct27-algebra-global-gaussian-shadow-package-probe.json').write_text(json.dumps(rows,indent=2)+'\n')
