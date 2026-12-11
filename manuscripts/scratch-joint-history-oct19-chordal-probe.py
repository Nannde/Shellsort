from itertools import permutations,combinations
from random import Random
exec(open('scratch-joint-history-oct19-actual-probe.py').read().split('rng=Random')[0])
def induced6(src,word,m):
 a=list(src);h=set()
 for i,j in word:
  if a[i]>a[j]:a[i],a[j]=a[j],a[i];h.add((i,j))
 for xs in combinations(range(m),3):
  for ys in combinations(range(m,2*m),3):
   e={(i,j) for i,j in h if i in xs and j in ys}
   if len(e)==6 and all(sum((i,j) in e for j in ys)==2 for i in xs) and all(sum((i,j) in e for i in xs)==2 for j in ys):return xs,ys,h
rng=Random(19)
for m in (3,4,8):
 word=es(m) if m!=3 else [(i,m+j) for i in range(m) for j in range(m)]
 for t in range(20000):
  src=list(range(2*m));rng.shuffle(src)
  if m==3:rng.shuffle(word)
  z=induced6(src,word,m)
  if z:
   print('found',m,src,z,'word',word,flush=True);break
 else:print('none',m,flush=True)
