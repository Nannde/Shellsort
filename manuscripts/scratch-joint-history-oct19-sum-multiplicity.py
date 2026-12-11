from random import Random
from collections import defaultdict
exec(open('scratch-joint-history-oct19-protected-ferrers.py').read().split("if __name__")[0])
for m in (4,8,16,32):
 rng=Random(m);viol=None
 for trial in range(10000):
  src=rng.sample(range(2*m),2*m);H,_,_=trace(src,gates(m));counts=defaultdict(list)
  for i,j in H:counts[(i+j-m)%m].append((i,j-m))
  # possible capacity by same physical sum collision endpoints chronology
  best=max(map(len,counts.values()),default=0)
  if best>m.bit_length():viol=src,best,max(counts.values(),key=len);break
 print(m,viol,flush=True)
