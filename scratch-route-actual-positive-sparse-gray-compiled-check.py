"""All-parameter sparse all-unit Gray block, using the compiled offset."""
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('tb','scratch-route-global-positive-two-bank.py').load_module()
for a in range(2,9):
 h=2**a;m=h*h
 L=[l for l in range(h-1) if (h-2-l).bit_count()%2==0];K=len(L)
 C=[j*h+h-1 for j in range(K)]
 priority={x:i for i,x in enumerate(M.reflected(2*m))}
 events=sorted((priority[c-l+m-1],l,c) for l in L for c in C)
 roworder=[]
 for _,l,c in events:
  if not roworder or roworder[-1]!=l:roworder.append(l)
 cols=[c for _,l,c in events if l==roworder[0]]
 assert len(roworder)==K
 assert all([c for _,l,c in events if l==row]==cols for row in roworder)
 values={l:K+i for i,l in enumerate(roworder)}
 values.update({m+c:K-1-j for j,c in enumerate(cols)})
 for _,l,c in events:
  assert values[l]==values[m+c]+1
  values[l],values[m+c]=values[m+c],values[l]
 assert len(events)==K*K
 print(dict(a=a,ambient_per_side=m,active_keys=2*K,unit_successes=K*K,all_passed=True),flush=True)
