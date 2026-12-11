def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def profile(m,w):
 cur=list(range(m+1));A=[0]*(m+1);digits=[[] for _ in range(m+1)]
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
   if a:digits[i].append((q,a,e,z))
  cur=nxt
 return A,cur,digits
m=100;w=(97,93,77,49,27,19,13,1)
A,c,d=profile(m,w)
V=max(sum(A[1:j+1])+(m-j)*A[j] for j in range(1,m+1))
print('maxA',max(A[1:]),'sum',sum(A[1:]),'V',V,'nonzero_final',sum(z!=0 for z in c[1:]))
print('bad',[(i,A[i],c[i]) for i in range(1,m+1) if A[i]>4 or c[i]!=0][:20])
print('distribution',{k:A[1:].count(k) for k in set(A[1:])})

