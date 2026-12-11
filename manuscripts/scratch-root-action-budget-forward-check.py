def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def profile(m,w):
 cur=list(range(m+1));A=[0]*(m+1);bad=[]
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 return A,cur
cases=[(100,(95,83,79,71,61,55,53,1)),(100,(47,29,7,1)),(100,(59,39,35,29,27,21,17,1))]
for m,w in cases:
 A,c=profile(m,w)
 V=max(sum(A[1:j+1])+(m-j)*A[j] for j in range(1,m+1))
 print(m,w,'maxA',max(A[1:]),'V',V,'bad',[(i,A[i],c[i])for i in range(1,m+1)if A[i]>4 or c[i]!=0][:5])

