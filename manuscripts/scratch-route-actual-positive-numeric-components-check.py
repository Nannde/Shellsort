"""Fresh literal check: complete numeric inverse = equality-component IS."""
from itertools import permutations
from random import Random

def held(y,g):return all(y[i]<y[i+g]for i in range(len(y)-g))

def run(Y,g,S):
 n=len(Y);m=n-g;zero=m;parent=list(range(m+1))
 def find(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 def join(a,b):parent[find(a)]=find(b)
 def var(i):return i if 0<=i<m else zero
 for R in S:
  for i in range(-max(g,R),n):
   if 0<=i+g<n and 0<=i+R<n and (0<=i<m or 0<=i+R<m):
    if Y[i+g]>=Y[i+R]:join(var(i),var(i+R))
 conflicts=set();forced=set()
 for i in range(m):
  change_i={i:Y[i+g],i+g:Y[i]}
  if any(a+R in change_i and change_i[a]>=change_i[a+R]
         for R in S for a in change_i):forced.add(i)
  for j in range(i+1,m):
   if j==i+g:conflicts.add((i,j));continue
   change=dict(change_i);change.update({j:Y[j+g],j+g:Y[j]})
   if any(a+R in change and change[a]>=change[a+R]
          for R in S for a in change):conflicts.add((i,j))
 checked=0
 for mask in range(1<<m):
  B=[(mask>>i)&1 for i in range(m)]+[0]
  comp={};component_ok=True
  for i,b in enumerate(B):
   c=find(i)
   if c in comp and comp[c]!=b:component_ok=False
   comp[c]=b
  predicted=component_ok and not any(B[i]for i in forced)and not any(B[i]and B[j]for i,j in conflicts)
  matching=not any(B[i]and B[i+g]for i in range(max(0,m-g)))
  X=list(Y)
  if matching:
   for i in range(m):
    if B[i]:X[i],X[i+g]=X[i+g],X[i]
  actual=matching and all(held(X,R)for R in S)
  assert predicted==actual,(Y,g,S,B,predicted,actual,parent,conflicts,forced)
  checked+=1
 return checked

if __name__=='__main__':
 rng=Random(854132);fibers=bits=0
 for n in range(2,8):
  for Y in permutations(range(n)):
   for g in range(1,n):
    if not held(Y,g):continue
    available=[R for R in range(1,n)if held(Y,R)]
    cases=[available, [R for R in available if R!=g]]
    if len(available)>2:cases.append(rng.sample(available,2))
    for S in cases:bits+=run(Y,g,S);fibers+=1
 print(dict(fibers=fibers,inverse_bitsets=bits,status='pass'))
