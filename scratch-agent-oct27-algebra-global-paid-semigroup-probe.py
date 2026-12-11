from math import sqrt,log2,log
from functools import lru_cache
from pathlib import Path
import json,time

def search(N,mode):
 h=(N-1).bit_length();H=2**h;mask=(1<<H)-1
 vmasks=[sum(1<<g for g in range(2**v,H,2**(v+1))) for v in range(h)]
 vac=[((H//2**v)|1)*2**v for v in range(h)]
 # H dyadic capacity is vacuous; exact positive semigroup underH.
 def add(S,g):
  new=S;j=g
  while j<H:
   new|=new<<j;new&=mask;j*=2
  return new
 def stock(S):
  aa=[]
  for v in range(h):
   bits=S&vmasks[v]
   aa.append((bits&-bits).bit_length()-1 if bits else vac[v])
  return (sum(a*a-4**v for v,a in enumerate(aa))/4,aa)
 S=1;Vraw,aa=stock(S);V=(N*N-1)/3;fee=0;rows=[]
 while not (S>>1)&1 and len(rows)<3*h*h:
  best=None
  # Every candidate is a real new pass; arithmetic merely predicts postcondition.
  for g in range(1,min(N,H)):
   if S>>g&1:continue
   ss=add(S,g);vv,av=stock(ss);cost=4*sqrt(V)/g+2
   gain=Vraw-vv
   if mode=='raw':score=gain/cost
   elif mode=='log':score=(log2(Vraw+2)-log2(vv+2))/cost
   else:score=(log2(Vraw+2)**2-log2(vv+2)**2)/cost
   cand=(score,g,-vv,ss,av,cost)
   if best is None or cand[:3]>best[:3]:best=cand
  if best is None:break
  _,g,neg,S,aa,cost=best;Vraw=-neg;V=min(V,Vraw);fee+=cost
  rows.append(dict(g=g,fee=cost,V=V,Vraw=Vraw,basis=aa))
 return dict(N=N,mode=mode,passes=len(rows),fee=fee,norm=fee/max(1,h*h),rows=rows)
rows=[]
for N in (16,32,64,128,256,512,1024):
 for mode in ('raw','log','squarelog'):
  z=search(N,mode);rows.append(z);print(N,mode,z['passes'],round(z['fee'],3),round(z['norm'],3),flush=True)
Path('scratch-agent-oct27-algebra-global-paid-semigroup-probe.json').write_text(json.dumps(rows,indent=2)+'\n')
