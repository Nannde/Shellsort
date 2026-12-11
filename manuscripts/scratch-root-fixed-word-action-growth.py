def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def eval(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 return max(A[1:]),sum(A[1:]),max(i for i,z in enumerate(cur) if z==0),sum(z==0 for z in cur[1:])
for w in ((17,7,3,1),(19,9,3,1),(27,9,3,1),(63,61,27,21,9,3,1)):
 for m in (30,40,64,100):
  print(w,m,eval(m,w))

