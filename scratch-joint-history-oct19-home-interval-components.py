from importlib.machinery import SourceFileLoader
M=SourceFileLoader('pf','scratch-joint-history-oct19-protected-ferrers.py').load_module()
from random import Random
import json

def intervals(src,m):
 a=src[:];word=M.gates(m);# first round is cyclicshift1
 first=[(i,m+(i+1)%m) for i in range(m)]
 for i,j in first:
  if a[i]>a[j]:a[i],a[j]=a[j],a[i]
 lo=[a[i] for i in range(m)];hi=[a[m+(i+1)%m] for i in range(m)]
 E=[]
 for i,j in word:
  if a[i]>a[j]:
   k=(j-m-1)%m;A,B=a[i],a[j];assert lo[i]>hi[k]
   old=[(lo[v],hi[v]) for v in range(m)]
   oldcomp=[{v} for v in range(m)]
   parent=list(range(m))
   def root(v):
    while parent[v]!=v:v=parent[v]
    return v
   for u in range(m):
    for v in range(u):
     if max(lo[u],lo[v])<=min(hi[u],hi[v]):parent[root(u)]=root(v)
   csize=sum(root(v)==root(i) for v in range(m));dsize=sum(root(v)==root(k) for v in range(m));same=root(i)==root(k)
   E.append((i,k,A-B,same,csize,dsize))
   a[i],a[j]=B,A;lo[i]=B;hi[k]=A
 return E
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 a=json.loads(line.split('source=')[1]);m=len(a)//2
 if m>32:break
 E=intervals(a,m);print(m,len(E),sum(e[3] for e in E),'componentmerge',sum(not e[3] for e in E),flush=True)
