def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def evalword(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 s=V=0
 for j in range(1,m+1):
  s+=A[j];V=max(V,s+(m-j)*A[j])
 return max(A[1:]),sum(A[1:]),V
for m,w in [(103,(63,61,27,21,9,3,1)),(358,(237,81,27,9,3,1)),(364,(243,81,27,9,3,1)),(100,(95,83,79,71,61,55,53,1))]:
 print(m,w,evalword(m,w))

