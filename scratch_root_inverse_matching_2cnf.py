"""Pure finite exact inverse-fiber validation; no registered files written."""
from itertools import permutations
import random

def held(y,h): return all(y[i]<y[i+h] for i in range(len(y)-h))
def tilings(n,g):
 edges=n-g
 def rec(i,chosen,used):
  if i==edges:yield tuple(chosen);return
  yield from rec(i+1,chosen,used)
  if i not in used and i+g not in used:
   yield from rec(i+1,chosen+[i],used|{i,i+g})
 yield from rec(0,[],set())

def clauses(y,g,anchors):
 n=len(y);out=[]
 # Clause (not b_u OR b_v); negative v means unit not b_u.
 # A pair (u,v,False) is not b_u OR not b_v.
 for i in range(n-g):
  if i-g>=0:out.append((i,i-g,False))
 for R in anchors:
  for i in range(n-R):
   j=i+R
   if i+g<n and y[i+g]>y[j]:out.append((i,j if j+g<n else -1,True))
   if j>=g and y[i]>y[j-g]:out.append((j-g,i-g if i>=g else -1,True))
   if i+g<n and j>=g and y[i+g]>y[j-g]:out.append((i,j-g,False))
 return out

def allows(B,cs):
 return all(u not in B or ((v in B) if positive else v not in B) for u,v,positive in cs)

def check(y,g,anchors):
 assert held(y,g) and all(held(y,R) for R in anchors)
 cs=clauses(y,g,anchors);count=0
 for bb in tilings(len(y),g):
  B=set(bb);x=list(y)
  for i in bb:x[i],x[i+g]=y[i+g],y[i]
  actual=all(held(x,R) for R in anchors)
  logical=allows(B,cs)
  assert actual==logical,(y,g,anchors,bb,x,cs)
  if actual:
   assert held(x,2*g) and held(x,3*g)
   z=list(x)
   for r in range(g):z[r::g]=sorted(z[r::g])
   assert z==list(y)
  count+=1
 return count

if __name__=='__main__':
 total=outputs=0
 for n in range(2,8):
  for y in permutations(range(n)):
   for g in range(1,n):
    if not held(y,g):continue
    anchors=[R for R in range(1,n) if R!=g and held(y,R)]
    total+=check(y,g,anchors);outputs+=1
  print(dict(n=n,outputs=outputs,tilings=total),flush=True)
 rng=random.Random(71017)
 for t in range(1200):
  n=rng.randrange(8,23);y=list(range(n));rng.shuffle(y);g=rng.randrange(max(1,n//3),n)
  for r in range(g):y[r::g]=sorted(y[r::g])
  anchors=[R for R in range(1,n) if R!=g and held(y,R)]
  total+=check(y,g,anchors);outputs+=1
 print(dict(status='PASS',outputs=outputs,tilings=total),flush=True)

