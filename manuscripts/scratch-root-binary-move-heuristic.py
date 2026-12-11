import random,math
def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def prof(m,word):
 A=[0]*(m+1);cur=list(range(m+1))
 for q in word:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 return A
def obj(m,word):
 A=prof(m,word);s=0;V=0
 for j in range(1,m+1):
  s+=A[j];V=max(V,s+(m-j)*A[j])
 return V,A
def search(m,tries=80,iters=3000):
 odd=list(range(1,m+1,2))
 best=(10**30,())
 for seed in range(tries):
  rng=random.Random(100000+m*97+seed)
  # start pure3, then random selected odd gaps; always include1
  sel={1,3}
  for q in odd[2:]:
   if rng.random()<min(.35,4/max(4,math.log2(m))):sel.add(q)
  cur=tuple(sorted(sel,reverse=True));v,_=obj(m,cur)
  for _ in range(iters):
   ns=set(cur)
   q=rng.choice(odd)
   if q==1:continue
   if q in ns:ns.remove(q)
   elif rng.random()<.8:ns.add(q)
   else:
    ns.remove(rng.choice(tuple(ns-{1})));ns.add(q)
   nw=tuple(sorted(ns,reverse=True));nv,_=obj(m,nw)
   if nv<v or rng.random()<math.exp((v-nv)/max(1,0.04*m)):
    cur,v=nw,nv
   if v<best[0]:best=(v,cur)
 return best
for m in (20,32,48,64,96,128,192):
 v,w=search(m,tries=30,iters=1200)
 print(m,v,round(v/m,4),len(w),w[:20])

