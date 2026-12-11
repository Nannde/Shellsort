def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def evalw(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 s=V=0
 for j in range(1,m+1):
  s+=A[j];V=max(V,s+(m-j)*A[j])
 return max(A[1:]),sum(A[1:]),V,all(z==0 for z in cur[1:])
for typ in ('mersenne','powers2minus1','fibodd'):
 for m in (32,64,128,256,512):
  if typ=='mersenne':w=tuple(2**k-1 for k in range(1,20) if 2**k-1<=m)[::-1]
  elif typ=='powers2minus1':w=tuple(2**k-1 for k in range(1,20) if 2**k-1<=m)[::-1]
  else:w=(1,)
  print(typ,m,w,evalw(m,w))

