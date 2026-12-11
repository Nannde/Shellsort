def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def radius(w,K,limit=10000):
 last=0;maxA=0
 for m in range(1,limit+1):
  cur=list(range(m+1));A=[0]*(m+1)
  for q in w:
   nxt=[]
   for i,e in enumerate(cur):
    z,a=step(e,q);nxt.append(z);A[i]+=a
   cur=nxt
  ma=max(A[1:]);ok=ma<=K and all(z==0 for z in cur[1:])
  if not ok:return last,m,ma
  last=m
 return last,None,None
for k in range(2,8):
 w=tuple(3**j for j in range(k-1,-1,-1))
 print('pure',k,w,radius(w,k,2000))
for w,K in [((237,81,27,9,3,1),6),((63,61,27,21,9,3,1),5),((201,69,27,9,3,1),5)]:
 print('cand',w,K,radius(w,K,2000))

