"""Literal actual two-bank primary restriction, including its true offset."""
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('tb','scratch-route-global-positive-two-bank.py').load_module()
for a in range(2,6):
 h=2**a;m=h*h;D=4*m;R=D+1
 build=M.build(D,R);phase=build['phases'][-1];word=build['word'][phase['middle']:phase['end']]
 priority={g:i for i,g in enumerate(word)}
 L=[l for l in range(h) if (h-1-l).bit_count()%2==0];K=len(L)
 C=[j*h+h-1 for j in range(K)]
 ev=sorted((priority[R+2*m+2*(c-l)],l,c) for l in L for c in C)
 rows=[]
 for _,l,c in ev:
  if not rows or rows[-1]!=l:rows.append(l)
 cols=[c for _,l,c in ev if l==rows[0]]
 assert len(rows)==K and all([c for _,l,c in ev if l==r]==cols for r in rows)
 v={r:K+i for i,r in enumerate(rows)};v.update({m+c:K-1-j for j,c in enumerate(cols)})
 for _,l,c in ev:
  assert v[l]==v[m+c]+1;v[l],v[m+c]=v[m+c],v[l]
 print(dict(a=a,node=D,ambient_per_side=m,K=K,actualprimary_unit=K*K),flush=True)

