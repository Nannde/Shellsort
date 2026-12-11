"""Actual affine rank-edge neutral-strand diagnostic, no frozen imports."""
from itertools import permutations

def compositions(total,parts,prefix=()):
 if parts==1:yield prefix+(total,);return
 for t in range(total+1):yield from compositions(total-t,parts-1,prefix+(t,))

def counts(z):
 a=[0]
 for j in range(1,len(z)):a.append(a[-1]+1-z[j])
 return a

def chip(a):return [2+a[-1]-a[0]]+[1+a[r-1]-a[r] for r in range(1,len(a))]
def update(a,g):
 q=len(a);t,s=divmod(g,q);e=[a[r]-a[(r-s)%q]-t-int(r<s) for r in range(q)]
 assert all(e[r]+e[(r+s)%q]<=0 for r in range(q))
 u=[max(0,v) for v in e]
 return [a[r]-u[r]+u[(r+s)%q] for r in range(q)],e

def check(q):
 H=q*(q-1)//2;basis=[g for g in range(H,H+q) if g//q<g%q]
 checked=neutral=feemoves=0;neutral_events={}
 for ww in permutations(basis):
  for zz in compositions(q+1,q):
   a=counts(zz);base=sorted(zz)
   b=[]
   for g in ww:a,e=update(a,g)
   if sorted(chip(a))!=base:continue
   for r in range(q):
    if not zz[r]:continue
    c=counts(zz);c[r]+=1;shift=c[0];c=[v-shift for v in c]
    old=chip(c);p=r;fee=0
    for g in ww:
     t,s=divmod(g,q);new,e=update(c,g)
     # This is the upper binary background; marker routing belongs to lower.
     c=new
    if sorted(chip(c))!=sorted(old):continue
    neutral+=1
    lo=counts(zz);p=r
    for g in ww:
     new,e=update(lo,g);s=g%q;L=int(e[p]>=0);R=int(e[(p+s)%q]>0)
     assert L+R<=1
     fee+=L;p=(p-s*L+s*R)%q;lo=new
    Z=chip(lo);pair=(zz[r],zz[(r+1)%q]);pair2=(Z[p],Z[(p+1)%q])
    if pair[0]!=pair[1]+1:assert pair==pair2
    else:assert pair2[0]==pair2[1]+1
    feemoves+=fee
    neutral_events[pair[0]-pair[1]]=neutral_events.get(pair[0]-pair[1],0)+fee
    checked+=1
 print(dict(q=q,neutral_edges=neutral,fee=feemoves,fee_by_chip_difference=neutral_events),flush=True)
if __name__=='__main__':
 import sys
 for q in map(int,sys.argv[1:] or ['4','6','8']):check(q)
