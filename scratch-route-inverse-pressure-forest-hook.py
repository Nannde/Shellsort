"""Exact cyclic plane-forest Hook for arbitrary coprime anchors d<R.
New research constructor and identity checks; no fee upper is asserted.
"""
from fractions import Fraction
from math import gcd,prod

def from_chips(z,step=1):
 R=len(z);mass=sum(z);k=R-mass
 assert min(z)>=0 and 1<=k<=R and gcd(step,R)==1
 base=tuple((j*step)%R for j in range(R));pref=[0]
 for i in base[:-1]:pref.append(pref[-1]+z[i]-1)
 start=min(range(R),key=pref.__getitem__);order=base[start:]+base[:start]
 kids=[[]for _ in z];par=[None]*R;stack=[];roots=[];end=[0]*R
 for t,r in enumerate(order):
  while stack and stack[-1][1]==0:
   v,_=stack.pop();end[v]=t
  if stack:
   v=stack[-1][0];kids[v].append(r);par[r]=v;stack[-1][1]-=1
  else:roots.append(r)
  stack.append([r,z[r]])
 while stack:
  v,n=stack.pop();assert n==0;end[v]=R
 idx={r:t for t,r in enumerate(order)};size=tuple(end[r]-idx[r]for r in range(R))
 assert len(roots)==k and sum(size[r]for r in roots)==R and all(s>0 for s in size)
 return dict(chips=tuple(z),step=step%R,R=R,roots=tuple(roots),order=order,parent=tuple(par),children=tuple(tuple(v)for v in kids),size=size,hook=prod(size))

def from_counts(d,R,a):
 assert len(a)==R and 0<d<R and gcd(d,R)==1
 z=[]
 for j in range(R):
  i=(j-d)%R;ell=(i+d)//R
  z.append(ell+a[i]-a[j])
 assert min(z)>=0 and sum(z)==d
 return from_chips(z,(-d)%R)

def edge_ratio(F,r):
 R=F['R'];z=F['chips'];assert z[r]>=1
 C=F['children'][r][-1];s=F['size'][r];h=s-F['size'][C]
 v=(r-F['step'])%R
 stop=F['parent'][r] if F['parent'][r]is not None else(r if len(F['roots'])==1 else None)
 u=v;path=[];ratio=Fraction(h,s)
 while u!=stop:
  assert u is not None;path.append(u);ratio*=Fraction(F['size'][u]+h,F['size'][u]);u=F['parent'][u]
 return dict(ratio=ratio,remainder=h,old_size=s,growing_path=tuple(path))

def compositions(n,k,p=()):
 if k==1:yield p+(n,);return
 for j in range(n+1):yield from compositions(n-j,k-1,p+(j,))

if __name__=='__main__':
 import json
 rows=[]
 for R in range(2,10):
  cases=edges=rotations=0
  for d in range(1,R):
   if gcd(d,R)>1:continue
   for z in compositions(d,R):
    F=from_chips(z,(-d)%R);cases+=1
    rotated=z[1:]+z[:1];assert from_chips(rotated,(-d)%R)['hook']==F['hook'];rotations+=1
    for r in range(R):
     if not z[r]:continue
     out=list(z);out[r]-=1;out[(r+d)%R]+=1;G=from_chips(out,(-d)%R);ratio=edge_ratio(F,r)['ratio']
     assert ratio==Fraction(G['hook'],F['hook']),(d,R,z,r,ratio,F,G)
     assert ratio>=Fraction(1,d+1);edges+=1
  row=dict(R=R,cyclic_forests=cases,legal_rank_edges=edges,rotation_checks=rotations);rows.append(row);print(row,flush=True)
 open('scratch-route-inverse-pressure-forest-hook.json','w').write(json.dumps(rows,indent=2))

