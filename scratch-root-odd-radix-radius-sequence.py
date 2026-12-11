def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def radius(word,K,lim=20000):
 last=0
 for m in range(1,lim+1):
  cur=list(range(m+1));A=[0]*(m+1)
  for q in word:
   nxt=[]
   for i,e in enumerate(cur):
    z,a=step(e,q);nxt.append(z);A[i]+=a
   cur=nxt
  if max(A[1:])>K or any(cur[1:]):return last
  last=m
 return last
for b in (3,5,7,9):
 print('b',b,[radius(tuple(b**j for j in range(k-1,-1,-1)),k,5000) for k in range(1,7)])

