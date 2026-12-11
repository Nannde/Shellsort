import random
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
    if z not in out or c+abs(d)<out[z]:out[z]=c+abs(d)
  st=out
 return st
def pref(st,K):
 z=0
 while st.get(z,99)<=K:z+=1
 return z-1
for K in (2,3,4):
 for p in (4,8,12):
  m=100;odd=list(range(1,m+1,2));rng=random.Random(8000+K*100+p);best=(0,None)
  for _ in range(16):
   ss={1}
   while len(ss)<p:ss.add(rng.choice(odd))
   w=tuple(sorted(ss,reverse=True));v=pref(reachable(w,K),K)
   for it in range(400):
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
    if nv>=v or rng.random()<.01:w,v=nw,nv
    if v>best[0]:best=(v,w)
  print(K,p,best[0],best[1])

