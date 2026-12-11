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
 return A,cur
for m,w in [(20,(9,7,3,1)),(32,(21,9,7,3,1)),(48,(21,9,3,1)),(64,(63,61,27,21,9,3,1))]:
 A,c=profile(m,w)
 print(m,w,'maxA',max(A[1:]),'sum',sum(A[1:]),'tail',[(i,A[i]) for i in range(1,m+1) if A[i]==max(A[1:])][:5])

