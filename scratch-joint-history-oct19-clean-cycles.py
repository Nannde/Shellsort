from itertools import combinations
from random import Random
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('pf','scratch-joint-history-oct19-protected-ferrers.py').load_module()
def cleanedges(src,m):
 a=src[:];dead=set();H=set()
 for i,j in M.gates(m):
  if a[i]>a[j]:
   if a[i]==a[j]+1:
    if i not in dead and j not in dead:H.add((i,j))
   else:dead.update((i,j))
   a[i],a[j]=a[j],a[i]
 return H
rng=Random(19)
for m in (4,8,16):
 found=None
 for tr in range(5000):
  src=rng.sample(range(2*m),2*m);H=cleanedges(src,m)
  if len(H)<6:continue
  for xs in combinations(range(m),3):
   yy=set(j for i,j in H if i in xs)
   for ys in combinations(yy,3):
    es={(i,j) for i,j in H if i in xs and j in ys}
    if len(es)==6 and all(sum((i,j) in es for j in ys)==2 for i in xs) and all(sum((i,j) in es for i in xs)==2 for j in ys):found=src,xs,ys;break
   if found:break
  if found:break
 print(m,found,flush=True)
