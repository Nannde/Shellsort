import random
def reachable(word,K):
 st={0:0}
 for q in reversed(word):
  r=(q-1)//2;out={}
  for v,c in st.items():
   if abs(v)>r:continue
   out[v]=min(out.get(v,999),c)
   for d in range(-K,K+1):
    if d and c+abs(d)<=K:
     z=q*d+(v if d%2==0 else -v)
     out[z]=min(out.get(z,999),c+abs(d))
  st=out
 return st
def pref(st,K):
 z=0
 while st.get(z,999)<=K:z+=1
 return z-1
def search(m,K,p,restarts=30,iters=700):
 odd=list(range(1,m+1,2));rng=random.Random(55100+m+K*100+p);best=(0,None)
 for _ in range(restarts):
  ss={1}
  while len(ss)<p:ss.add(rng.choice(odd))
  w=tuple(sorted(ss,reverse=True));v=pref(reachable(w,K),K)
  for _ in range(iters):
   ns=set(w);q=rng.choice(odd)
   if q==1:continue
   if q in ns:
    ns.remove(q)
    if len(ns)==1:ns.add(rng.choice([z for z in odd if z not in ns]))
   else:
    rem=[z for z in ns if z!=1]
    if not rem:continue
    ns.remove(rng.choice(rem));ns.add(q)
   nw=tuple(sorted(ns,reverse=True));nv=pref(reachable(nw,K),K)
   if nv>=v or rng.random()<.005:w,v=nw,nv
   if v>best[0]:best=(v,w)
 return best
for K in (5,6):
 for p in (6,8,10,12,16):
  v,w=search(400,K,p,restarts=20,iters=500)
  print(K,p,v,w)

