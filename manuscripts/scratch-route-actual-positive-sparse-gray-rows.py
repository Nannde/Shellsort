from importlib.machinery import SourceFileLoader
M=SourceFileLoader('tb','scratch-route-global-positive-two-bank.py').load_module()
for a in range(2,8):
 n=2**a;m=n*n;k=n//2
 order=M.reflected(4*m);priority={x:i for i,x in enumerate(order)}
 ls=[l for l in range(n) if (n-1-l).bit_count()%2==0]
 rs=[j*n+n-1 for j in range(k)]
 events=sorted(((priority[(r-l)%(4*m)],l,r) for l in ls for r in rs))
 roworder=[]
 for _,l,r in events:
  if not roworder or roworder[-1]!=l:roworder.append(l)
 colseqs=[[r for _,l,r in events if l==row] for row in roworder]
 assert len(roworder)==k and len(set(tuple(t) for t in colseqs))==1
 cols=colseqs[0];vals={row:k+i for i,row in enumerate(roworder)};vals.update({m+r:k-1-j for j,r in enumerate(cols)})
 units=0
 for _,l,r in events:
  assert vals[l]==vals[m+r]+1,(a,l,r,vals[l],vals[m+r])
  vals[l],vals[m+r]=vals[m+r],vals[l];units+=1
 print(dict(a=a,ambient=m,k=k,moves=units,allunit=True,rowfirst=roworder[:6],colfirst=cols[:6]),flush=True)

