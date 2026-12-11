from itertools import permutations

def held(x,g): return all(x[i]<x[i+g] for i in range(len(x)-g))
def inv(x,g): return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+g,len(x),g))
def sortgap(x,g):
 y=list(x);w=0
 for i in range(g,len(y)):
  v=y[i];j=i
  while j>=g and y[j-g]>v:y[j]=y[j-g];j-=g;w+=1
  y[j]=v
 return y,w
count=0;ratio=(0,None)
for n in range(2,9):
 for x in permutations(range(n)):
  for r in range(1,n):
   if not held(x,r):continue
   for g in range(r+1,n):
    y,w=sortgap(x,g);h=g-r;v=inv(y,h);count+=1
    if w and not v: raise AssertionError(('locking',n,r,g,x,y,w))
    if w>v:
     print('countbound false',n,r,g,x,y,w,v,'cases',count,flush=True);raise SystemExit
 print('n',n,'cases',count,flush=True)
print('all true',count)
