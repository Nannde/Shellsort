def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def forward(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 return A,cur
def reachable(word,K):
 st={0:0}
 for q in reversed(word):
  r=(q-1)//2;out={}
  for v,c in st.items():
   if abs(v)>r:continue
   out[v]=min(out.get(v,999),c)
   for d in range(-K,K+1):
    if d==0 or c+abs(d)>K:continue
    z=q*d+(v if d%2==0 else -v)
    out[z]=min(out.get(z,999),c+abs(d))
  st=out
 return st
for w,K in [((3,1),2),((9,3,1),3),((27,9,3,1),4),((95,83,79,71,61,55,53,1),4)]:
 A,c=forward(100,w);st=reachable(w,K)
 good=[i for i in range(101) if A[i]<=K and c[i] in (0,)] 
 oracle=[i for i in range(101) if st.get(i,999)<=K]
 print(w,K,'forward<=K',len(good),'oracle',len(oracle),'equal',set(good)==set(oracle),'badF',[(i,A[i],c[i])for i in oracle if A[i]>K][:3])

