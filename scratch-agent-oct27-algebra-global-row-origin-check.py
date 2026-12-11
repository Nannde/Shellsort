from itertools import permutations,combinations
import json
from pathlib import Path
stats={'histories':0,'rows':0,'subsets':0,'internal':0,'external':0,'support_claims':0,'offset_row_checks':0}
for n in range(2,9):
 for pp in permutations(range(n)):
  a=list(pp);stats['histories']+=1
  for s in range((n-1).bit_length()-1,-1,-1):
   gaps=[2**s]+[2**s+2**j for j in range(s-1,-1,-1)]
   start=a[:];events=[]
   for g in gaps:
    if g>=n:continue
    touched=set()
    for i in range(g,n):
     j=i
     while j>=g and a[j-g]>a[j]:
      assert j not in touched and j-g not in touched
      touched|={j,j-g}
      events.append((g,j-g,j,a[j-g],a[j]))
      a[j-g],a[j]=a[j],a[j-g];j-=g
   # Every rank subset at n<=6; fixed complete family of intervals,
   # parity masks and selected arbitrary masks above6.
   masks=range(1,2**n) if n<=6 else set([2**n-1]+[sum(1<<x for x in range(lo,hi)) for lo in range(n) for hi in range(lo+1,n+1)]+[0x55&((1<<n)-1),0xaa&((1<<n)-1)])
   for mask in masks:
    support=[(1<<x) if mask>>x&1 else 0 for x in start]
    orig=start[:];internal=0
    for g,i,j,hi,lo in events:
     assert orig[i]==hi and orig[j]==lo
     si,sj=support[i],support[j]
     if si and sj:
      assert not (si&sj),(n,pp,s,mask,g,i,j,si,sj)
      union=si|sj;support[i]=union;support[j]=union
      internal+=1;stats['internal']+=1;stats['support_claims']+=1
     elif si or sj:
      support[i],support[j]=sj,si;stats['external']+=1
     orig[i],orig[j]=lo,hi
    assert orig==a
    k=mask.bit_count()
    import math
    assert internal<=k*math.log2(k)/2+1e-9
    stats['subsets']+=1
   D=sum(hi-lo for g,i,j,hi,lo in events)
   import math
   for d in range(1,n+1):
    # Exact average external count under uniform boundary shift.
    external_sum=0
    for offset in range(d):
     external_sum+=sum((hi+offset)//d!=(lo+offset)//d for g,i,j,hi,lo in events)
    assert external_sum==sum(min(d,hi-lo) for g,i,j,hi,lo in events)
    assert len(events)<=n*math.log2(d)/2+external_sum/d+1e-9
    assert len(events)<=n*math.log2(d)/2+D/d+1e-9
    stats['offset_row_checks']+=1
   stats['rows']+=1
print(json.dumps(stats,indent=2))
Path('scratch-agent-oct27-algebra-global-row-origin-audit.json').write_text(json.dumps(stats,indent=2)+'\n')
