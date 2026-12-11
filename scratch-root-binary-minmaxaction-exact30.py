def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def maxA(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 return max(A[1:]) if all(z==0 for z in cur[1:]) else 999
for m in range(2,31):
 odd=list(range(1,m+1,2));best=(999,None)
 for mask in range(1<<len(odd)):
  if not(mask&1):continue
  w=tuple(q for i,q in enumerate(odd) if mask>>i&1)[::-1]
  k=maxA(m,w)
  if k<best[0]:best=(k,w)
 print(m,best[0],best[1])

