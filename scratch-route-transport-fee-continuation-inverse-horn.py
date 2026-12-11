"""Exact matching inverse fiber as implications and pair conflicts.
Builds actual ordinary physical variables; exhaustive direct validation new.
"""
from itertools import product,permutations
from collections import deque
from random import Random

def fiber(y,g,old):
 n=len(y);vertices=list(range(max(0,n-g)));imp=[];conf=[];zero=set()
 # Edge variable i reverses actual output pair(i,i+g).
 for i in vertices:
  if y[i]>=y[i+g]:zero.add(i)
  if i+g<n-g:conf.append((i,i+g))
 for R in old:
  for i in range(n-R):
   j=i+R;assert y[i]<y[j]
   lp=i if i<n-g else None;lm=i-g if i>=g else None
   rp=j if j<n-g else None;rm=j-g if j>=g else None
   # An up-left bit that passes the right center forces right up.
   if lp is not None and y[i+g]>=y[j]:
    if rp is None:zero.add(lp)
    else:imp.append((lp,rp))
   # A down-right bit below the left center forces left down.
   if rm is not None and y[j-g]<=y[i]:
    if lm is None:zero.add(rm)
    else:imp.append((rm,lm))
   # All jointly altered endpoint values, including same bit affecting both.
   L=[(lp,y[i+g])]if lp is not None else[]
   if lm is not None:L.append((lm,y[i-g]))
   U=[(rp,y[j+g])]if rp is not None else[]
   if rm is not None:U.append((rm,y[j-g]))
   for b,a in L:
    for c,d in U:
     if a>=d:
      if b==c:zero.add(b)
      else:conf.append((b,c))
 return dict(n=n,g=g,vertices=vertices,implications=sorted(set(imp)),conflicts=sorted(set(tuple(sorted(c))for c in conf)),zeros=sorted(zero))

def accepts(F,bits):
 return not any(bits[i]for i in F['zeros'])and not any(bits[i]and not bits[j]for i,j in F['implications'])and not any(bits[i]and bits[j]for i,j in F['conflicts'])

def direct(y,g,bits,old):
 x=list(y);used=set()
 for i,b in enumerate(bits):
  if b:
   if i in used or i+g in used:return False
   used|={i,i+g};x[i],x[i+g]=y[i+g],y[i]
 if any(x[i]>=x[i+R]for R in old for i in range(len(x)-R)):return False
 # Exact output is y, because inverse uses adjacent matching pairs.
 z=list(x)
 for i in range(g,len(z)):
  a=z[i];j=i
  while j>=g and z[j-g]>a:z[j]=z[j-g];j-=g
  z[j]=a
 return z==list(y)

def closures(F):
 adj=[[]for _ in F['vertices']]
 for i,j in F['implications']:adj[i].append(j)
 result=[]
 for root in F['vertices']:
  seen={root};queue=deque([root])
  while queue:
   for j in adj[queue.popleft()]:
    if j not in seen:seen.add(j);queue.append(j)
  bits=[i in seen for i in F['vertices']]
  if accepts(F,bits):result.append(tuple(sorted(seen)))
 return result

if __name__=='__main__':
 rng=Random(171730);cases=bitsets=0
 for n in range(2,9):
  for _ in range(100):
   y=list(range(n));rng.shuffle(y);g=rng.randrange(1,n)
   # y output and already-held constraints, no arbitrary untruepremise.
   for r in range(g):
    vals=sorted(y[r::g]);y[r::g]=vals
   old=[R for R in range(1,n)if all(y[i]<y[i+R]for i in range(n-R))and rng.randrange(2)]
   F=fiber(y,g,old);found=False
   for bits in product((False,True),repeat=n-g):
    a=accepts(F,bits);b=direct(y,g,bits,old);assert a==b,(y,g,old,bits,F,a,b);found|=b and any(bits);bitsets+=1
   assert bool(closures(F))==found;cases+=1
 print(dict(actualoutputfibers=cases,exactinversebitsets=bitsets,hornclosure_nontrivial_feasibility='exact'))
