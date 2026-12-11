from itertools import permutations
from random import Random
exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
for m in (2,4,8,16):
 word=[(i,m+(i^c)) for c in gray(m) for i in range(m)]
 rr=Random(m);srcs=permutations(range(2*m)) if m<=4 else [rr.sample(range(2*m),2*m) for _ in range(10000)]
 best=(0,0)
 for src in srcs:
  w,p=verify(src,word,m)
  best=max(best,(p,w))
 print(m,best,flush=True)
