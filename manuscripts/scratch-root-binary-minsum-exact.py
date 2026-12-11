def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def evalsum(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 if any(cur[1:]):return 10**9
 return sum(A[1:])
for m in range(2,23):
 odd=list(range(1,m+1,2));best=(10**9,None)
 for mask in range(1<<len(odd)):
  if not(mask&1):continue
  w=tuple(q for i,q in enumerate(odd)if mask>>i&1)[::-1]
  s=evalsum(m,w)
  if s<best[0]:best=(s,w)
 print(m,best)

