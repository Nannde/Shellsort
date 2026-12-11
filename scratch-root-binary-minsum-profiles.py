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
 s=0;V=0
 for j in range(1,m+1):
  s+=A[j];V=max(V,s+(m-j)*A[j])
 return max(A[1:]),sum(A[1:]),V,A
rows=[(7,(7,3,1)),(12,(9,3,1)),(15,(15,7,3,1)),(20,(17,7,3,1)),(22,(15,7,3,1))]
for m,w in rows:
 k,s,V,A=evalword(m,w)
 print(m,w,'maxA',k,'sum',s,'V',V,'ratioV',V/m,'profile',A[1:])

