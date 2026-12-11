def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def obj(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 s=V=0
 for j in range(1,m+1):
  s+=A[j];V=max(V,s+(m-j)*A[j])
 return V
for m in (20,32,48,64):
 w=tuple(range((m//2)*2-1,0,-2))
 print(m,w,obj(m,w),obj(m,w)/m)

