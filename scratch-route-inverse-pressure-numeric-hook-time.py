"""Ordinary coherent rank-Hook sum under a complete pass, finite discovery."""
import importlib.util,random,math,json
s=importlib.util.spec_from_file_location('C','scratch-route-inverse-pressure-credit-transport.py');C=importlib.util.module_from_spec(s);s.loader.exec_module(C)
s=importlib.util.spec_from_file_location('M','scratch-route-inverse-pressure-multiresolution-forest.py');M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
def score(x,q):
 pos=[0]*len(x)
 for i,v in enumerate(x):pos[v]=i
 a=[0]*q;out=0
 for k in range(len(x)-1):
  a[pos[k]%q]+=1;out+=math.log(M.forest(q,q+1,tuple(a))['hook'])
 return out
rng=random.Random(935);rows=[]
for q in [4,8,16]:
 N=q*6;Cword=C.R.build(q,q+1,2)['word'];mn=(1e9,None);mx=(-1e9,None)
 for t in range(40):
  x=C.linear_extension(q,N,rng)
  for g in Cword:
   old=x[:];w=0
   for j0 in range(g,N):
    j=j0
    while j>=g and x[j-g]>x[j]:x[j-g],x[j]=x[j],x[j-g];w+=1;j-=g
   if w:
    d=score(x,q)-score(old,q)
    if d<mn[0]:mn=(d,(g,w,old,x[:]))
    if d>mx[0]:mx=(d,(g,w,old,x[:]))
 print(q,'mindrop',mn[0],'maxdrop',mx[0],flush=True);rows.append(dict(q=q,minimum=mn,maximum=mx))
open('scratch-route-inverse-pressure-numeric-hook-time.json','w').write(json.dumps(rows,indent=2))
