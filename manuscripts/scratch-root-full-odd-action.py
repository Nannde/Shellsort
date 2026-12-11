def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
for m in (10,30,100):
 w=tuple(range(m if m%2 else m-1,0,-2));cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 print(m,max(A[1:]),sum(A[1:]),[(i,A[i])for i in range(1,min(m,20)+1)])

