from pathlib import Path
from random import Random
import json
from scratch_root_anchored_rank_transfer import _ideal
rng=Random(20261018);out={'actual_dual_frontier_configurations':0,'exact_fifo_rank_edges':0,'cdf_first_moments':0}
for q in range(2,25):
 for b in range(1,9):
  R=b*q+1
  for it in range(20):
   z=[0]*q
   for _ in range(R):z[rng.randrange(q)]+=1
   a=[0]
   for r in range(1,q):a.append(a[-1]+b-z[r])
   m=min(a);a=tuple(x-m for x in a);B={r+q*j for r in range(q) for j in range(a[r])}
   f=tuple(j+R*sum(x%R==j for x in B) for j in range(R))
   predicted=tuple(r+q*a[r]+q*k for r in range(q) for k in range(z[r]))
   assert sorted(f)==sorted(predicted);out['actual_dual_frontier_configurations']+=1
   for r in range(q):
    if not z[r]:continue
    p=r+q*a[r];raw=tuple(x+int(j==r) for j,x in enumerate(a));assert _ideal(raw,(q,R))
    BB=B|{p};fp=tuple(j+R*sum(x%R==j for x in BB) for j in range(R))
    assert sorted(fp)==sorted((set(f)-{p})|{p+R});out['exact_fifo_rank_edges']+=1
    S=sum(sum(z[(r-j)%q] for j in range(L)) for L in range(1,q))
    assert S==b*q*(q-1)//2+q-1+sum(a)-p;out['cdf_first_moments']+=1
out['status']='PASS';Path(__file__).with_name('scratch-route-word-selection-dual-frontier-audit.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
