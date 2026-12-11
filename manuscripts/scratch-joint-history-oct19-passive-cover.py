exec(open('scratch-joint-history-oct19-protected-ferrers.py').read().split("if __name__")[0])
from collections import deque

def flow(m,H,P):
 n=2*m+2;s=2*m;t=s+1;adj=[[] for _ in range(n)];cap={}
 def add(a,b,c):
  adj[a].append(b);adj[b].append(a);cap[a,b]=c;cap[b,a]=0
 for i in range(m):add(s,i,sum(u==i for u,v in H))
 for j in range(m,2*m):add(j,t,sum(v==j for u,v in H))
 for i,j in P:add(i,j,len(H)+1)
 total=0
 while True:
  prev={s:None};q=deque([s])
  while q and t not in prev:
   u=q.popleft()
   for v in adj[u]:
    if v not in prev and cap[u,v]>0:prev[v]=u;q.append(v)
  if t not in prev:return total
  v=t;b=len(H)+1
  while v!=s:u=prev[v];b=min(b,cap[u,v]);v=u
  v=t
  while v!=s:u=prev[v];cap[u,v]-=b;cap[v,u]+=b;v=u
  total+=b
rng=Random(19)
for m in (4,8,16,32):
 maxw=0;best=None
 for z in range(1000):
  src=rng.sample(range(2*m),2*m);H,_,_=trace(src,gates(m));P={(i,j) for i in range(m) for j in range(m,2*m) if src[i]>src[j]}-H
  v=flow(m,H,P)
  if len(H)>maxw:maxw=len(H);best=(v,len(P),src)
 print(m,maxw,best[:2],flush=True)
