import random,math,json
def step(e,q):
 r=(q-1)//2;d=(e+r)//q
 return ((-1 if d&1 else 1)*(e-q*d),abs(d))
def obj(m,w):
 cur=list(range(m+1));A=[0]*(m+1)
 for q in w:
  nxt=[]
  for i,e in enumerate(cur):
   z,a=step(e,q);nxt.append(z);A[i]+=a
  cur=nxt
 s=V=0
 for j in range(1,m+1):
  s+=A[j];V=max(V,s+(m-j)*A[j])
 return V,A
def search(m):
 odd=list(range(1,m+1,2));best=(10**9,())
 for seed in range(8):
  rng=random.Random(47000+m*seed);sel={1,3}
  for q in odd[2:]:
   if rng.random()<0.25:sel.add(q)
  cur=tuple(sorted(sel,reverse=True));v,_=obj(m,cur)
  for _ in range(400):
   ns=set(cur);q=rng.choice(odd)
   if q!=1:
    if q in ns:ns.remove(q)
    else:ns.add(q)
   nw=tuple(sorted(ns,reverse=True));nv,_=obj(m,nw)
   if nv<=v or rng.random()<0.03:
    cur,v=nw,nv
   if v<best[0]:best=(v,cur)
 return {'m':m,'V':best[0],'ratio':best[0]/m,'word':best[1]}
out=[search(m) for m in (20,32,48,64)]
open('scratch-root-binary-move-heuristic-audit.json','w',encoding='utf-8').write(json.dumps({'status':'exploratory','rows':out,'scope':'heuristic only, no theorem'},indent=2))
print(json.dumps(out))

