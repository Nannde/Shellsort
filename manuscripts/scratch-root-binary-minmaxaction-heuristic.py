import random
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
 return max(A[1:]),sum(A[1:]),all(z==0 for z in cur[1:])
for m in (50,100,150):
 odd=list(range(1,m+1,2));rng=random.Random(9900+m);best=(999,None,None)
 for p in range(3,13):
  for restart in range(50):
   ss={1}
   while len(ss)<p:ss.add(rng.choice(odd))
   w=tuple(sorted(ss,reverse=True));v,s,ok=eval(m,w)
   for _ in range(800):
    ns=set(w);q=rng.choice(odd)
    if q==1:continue
    if q in ns:
     ns.remove(q)
     if len(ns)==1:ns.add(rng.choice([z for z in odd if z not in ns]))
    else:
     rem=[z for z in ns if z!=1]
     if not rem:continue
     ns.remove(rng.choice(rem));ns.add(q)
    nw=tuple(sorted(ns,reverse=True));nv,nsum,nok=eval(m,nw)
    if nok and (nv<v or (nv==v and nsum<s)) or (not ok and nok):
     w,v,s,ok=nw,nv,nsum,nok
    if ok and (v<best[0] or (v==best[0] and s<best[2])):best=(v,w,s)
 print(m,best)

