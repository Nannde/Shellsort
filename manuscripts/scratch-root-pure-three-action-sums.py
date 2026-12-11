def step(e,q):
 r=(q-1)//2
 d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def evalword(m,w):
 cur=list(range(m+1))
 A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q)
   nxt.append(z)
   A[i]+=a
  cur=nxt
 return max(A[1:]),sum(A[1:]),max(sum(A[1:j+1])+(m-j)*A[j] for j in range(1,m+1))
for m in (10,13,30,40,100):
 w=tuple(3**j for j in range(20,-1,-1) if 3**j<=m)
 print(m,w,evalword(m,w))

