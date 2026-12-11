from importlib.machinery import SourceFileLoader
M=SourceFileLoader('saturated','scratch-joint-history-oct19-saturated-sg.py').load_module()
from math import log
for h in (8,16,32):
 b,K=M.sg(h);q=len(b)//2;m=2*q;a=[None]*(2*m)
 for i in range(q):
  a[2*i]=b[i];a[m+2*((i-1)%q)+1]=b[q+i]
  a[2*i+1]=2*q+i;a[m+2*i]=3*q+i
 k=q+1;B,U=M.mat(a,k);C,V=M.mat(a,k+1);P={((g+1)%m):t+1 for t,g in enumerate(M.gray(m))};H=[0.,0.]
 for z,(T,UU) in enumerate(((B,U),(C,V))):
  Q=M.nearest(m,UU)
  for j,(r,i) in T.items():H[z]+=log(Q[j]-(r+1))
 # explicit telescoping product lower bound using actual selected roworder
 childrank={d:t+1 for t,d in enumerate(M.gray(2*q))};L=[l for l in range(h-1) if (h-2-l).bit_count()%2==0];Ys=[j*h+h-1 for j in range(K)];E=sorted((childrank[y-x+q-1],x,y) for x in L for y in Ys);rows=[]
 for _,x,y in E:
  if x not in rows:rows.append(x)
 cols=[y for _,x,y in E if x==rows[0]]
 # direct parent round priority from embedded physical edge
 def pp(t,s):
  i=2*rows[t];j=2*((cols[s]-1)%q)+1;return P[(j-i)%m]
 change=sum(log(q+1-pp(s+2,s))-log(q+1-pp(s+1,s)) for s in range(K-2))-log(q+1-pp(K-1,K-2))
 assert abs(change-(H[1]-H[0]))<1e-9
 assert change>=-log(q)
 print(h,'exactH',change,'lower',-log(q),flush=True)
