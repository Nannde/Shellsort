def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def profile(m,word):
 A=[0]*(m+1);cur=list(range(m+1))
 for q in word:
  for e in range(1,m+1): pass
  nxt=[]
  for e in cur:
   z,a=step(e,q);nxt.append(z);A[len(nxt)-1 if False else 0]+=0
  # recompute properly by indexed old
  nxt=[]; 
  for idx,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[idx]+=a
  cur=nxt
 return A
for m in range(2,19):
 odd=[q for q in range(1,m+1,2)]
 best=(10**9,None,None)
 for mask in range(1<<len(odd)):
  if not(mask&1):continue
  w=tuple(q for i,q in enumerate(odd) if mask>>i&1)[::-1]
  A=profile(m,w)
  V=max(sum(A[1:j+1])+(m-j)*A[j] for j in range(1,m+1))
  if V<best[0]:best=(V,w,sum(A[1:]))
 print(m,best)

