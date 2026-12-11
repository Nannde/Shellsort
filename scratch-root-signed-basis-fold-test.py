def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def profile(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 return A
for B in (4,8,16,24,32):
 ns=set(range(B))
 for u in range(1,B+2):ns.add(u*B)
 w=tuple(sorted([2*n+1 for n in ns if 2*n+1<=2*B*B+1],reverse=True))
 m=B*B
 A=profile(m,w)
 print(B,m,len(w),max(A[1:]),sum(A[1:]),max(sum(A[1:j+1])+(m-j)*A[j] for j in range(1,m+1)))


