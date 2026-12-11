"""Try physical hard biclique rank order under every actual even-child order.
Acyclic lifts become genuine finite ordinary permutations and literal replay.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from heapq import heappush,heappop

def module(name,file):
 s=spec_from_file_location(name,Path(__file__).with_name(file));m=module_from_spec(s);s.loader.exec_module(m);return m
W=module('W','scratch-route-entropy-fee-continuation-window-sweep.py')
H=module('H','scratch-route-entropy-fee-continuation-firstband-hard.py')

def trylift(d,b=1):
 R=b*d+1;child=W.build(d//2,R,'gray');C=child['conductor'];K=max(C,R)
 w=[r*R for r in range(d)]
 for h in [2*g for g in child['word']]:w=[min(w[r],h+w[(r-h)%d])for r in range(d)]
 odds=[g for g in range(K,K+d)if g%2];runs=[];cur=[]
 for g in odds:
  if g<w[g%d]:cur.append(g)
  elif cur:runs.append(cur);cur=[]
 if cur:runs.append(cur)
 best=max(runs,key=len);n=2
 while 2*n-1<=len(best):n*=2
 n//=2
 if n<2:return dict(d=d,status='smallrun')
 g0=best[0];m=n//2;offset=m-1
 sources=[2*i for i in range(m)]
 sinks=[g0+2*(offset+j)for j in range(m)]
 N=max(sinks)+1;gens=sorted(set([d,R]+[2*g for g in child['word']]))
 adj=[[]for _ in range(N)];deg=[0]*N;labels={}
 def edge(i,j,label):adj[i].append(j);deg[j]+=1;labels.setdefault((i,j),[]).append(label)
 for g in gens:
  for i in range(N-g):edge(i,i+g,('held',g))
 p=H.hard_order(n);vertices=sources+sinks;order=sorted(range(n),key=p.__getitem__)
 for i,j in zip(order,order[1:]):edge(vertices[i],vertices[j],('hardrank',i,j))
 ready=[i for i in range(N)if deg[i]==0];v=[None]*N
 for k in range(N):
  if not ready:
   active={i for i in range(N)if deg[i]>0};seen={};node=next(iter(active));trail=[]
   # Follow an incoming edge inside remaining graph, producing actual cycle.
   incoming={j:i for i in active for j in adj[i]if j in active}
   while node not in seen:seen[node]=len(trail);trail.append(node);node=incoming[node]
   cycle=trail[seen[node]:];witness=[]
   for j in range(len(cycle)):a=cycle[(j+1)%len(cycle)];z=cycle[j];witness.append((a,z,labels[(a,z)]))
   return dict(d=d,b=b,N=N,C=C,K=K,status='inconsistent',cycle=witness)
  i=heappop(ready);v[i]=k
  for j in adj[i]:
   deg[j]-=1
   if deg[j]==0:heappush(ready,j)
 assert all(v[i]<v[i+g]for g in gens for i in range(N-g))
 full=W.build(d,R,'gray');odd=[g for g in full['word']if g%2];fee=0;selected=set(vertices);selected_labels={v[i]for i in vertices};selectedfee=0
 for g in odd:
  assert all(v[i]<v[i+h]for h in(2*g,3*g)for i in range(N-h))
  for i in range(g,N):
   x=v[i];j=i
   while j>=g and v[j-g]>x:
    selectedfee+=(v[j-g]in selected_labels and x in selected_labels);fee+=1;v[j]=v[j-g];j-=g
   v[j]=x
 return dict(d=d,b=b,N=N,C=C,K=K,status='actualordinary',fee=fee,selectedfee=selectedfee,rho=fee/N,word=odd)

if __name__=='__main__':
 import json,sys
 rows=[]
 for d in tuple(map(int,sys.argv[1:]))or(8,16,32,64,128,256):
  r=trylift(d);rows.append(r);print(r,flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
