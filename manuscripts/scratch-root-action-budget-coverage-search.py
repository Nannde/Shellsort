import random
def reachable(word,K):
 states={0:0}
 for q in reversed(word):
  out=dict(states)
  for v,c in list(states.items()):
   for d in range(1,K-c+1):
    z=q*d+(v if d%2==0 else -v)
    if z>=0 and (z not in out or c+d<out[z]):out[z]=c+d
  states=out
 return states
def pref(st,K):
 z=0
 while st.get(z,99)<=K:z+=1
 return z-1
def search(m,K,p,iters=4000):
 odd=list(range(1,m+1,2));rng=random.Random(9000+m*11+K*101+p)
 best=(0,None)
 for _ in range(80):
  ss={1}
  while len(ss)<p:ss.add(rng.choice(odd))
  w=tuple(sorted(ss,reverse=True));v=pref(reachable(w,K),K)
  for _ in range(iters//80):
   ns=set(w);q=rng.choice(odd)
   if q==1:continue
   if q in ns:
    ns.remove(q)
    if len(ns)==1: ns.add(rng.choice([z for z in odd if z not in ns]))
   else:
    rem=[z for z in ns if z!=1]
    if not rem:continue
    ns.remove(rng.choice(rem));ns.add(q)
   nw=tuple(sorted(ns,reverse=True));nv=pref(reachable(nw,K),K)
   if nv>=v or rng.random()<0.01:w,v=nw,nv
   if v>best[0]:best=(v,w)
 return best
out=[]
for K in (2,3,4):
 for p in (4,6,8,12,16,24):
  v,w=search(100,K,p);out.append((K,p,v,w))
  print('K',K,'p',p,'prefix',v,'word',w)

