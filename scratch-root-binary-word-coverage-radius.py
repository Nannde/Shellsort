def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def maxm(word,K,limit=1000):
 last=0
 for m in range(1,limit+1):
  cur=list(range(m+1));A=[0]*(m+1)
  for q in word:
   nxt=[]
   for i,e in enumerate(cur):
    z,a=step(e,q);nxt.append(z);A[i]+=a
   cur=nxt
  if max(A[1:])>K or any(cur[1:]):return last,m,max(A[1:])
  last=m
 return last,None,None
for w,K in [((3,1),2),((7,3,1),3),((9,3,1),3),((17,7,3,1),4),((19,9,3,1),4),((27,9,3,1),4),((63,61,27,21,9,3,1),5)]:
 print(w,K,maxm(w,K,500))

