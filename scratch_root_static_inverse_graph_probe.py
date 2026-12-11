"""Explore exact numeric inverse conflict graphs on REAL static retained sets."""
from importlib.util import spec_from_file_location,module_from_spec
from random import Random
from collections import Counter

def load(n,p):
 s=spec_from_file_location(n,p);m=module_from_spec(s);s.loader.exec_module(m);return m
W=load('W','scratch-route-entropy-fee-continuation-window-sweep.py')
F=load('F','scratch_root_inverse_matching_2cnf.py')
def poset_source(n,S,rng):
 adj=[[] for _ in range(n)];deg=[0]*n
 for h in S:
  for i in range(n-h):adj[i].append(i+h);deg[i+h]+=1
 ready=[i for i in range(n) if not deg[i]];x=[0]*n
 for v in range(n):
  k=rng.randrange(len(ready));i=ready.pop(k);x[i]=v
  for j in adj[i]:
   deg[j]-=1
   if not deg[j]:ready.append(j)
 return x

def graph(y,g,S):
 m=len(y)-g;pa=list(range(m+1))
 def root(i):
  while pa[i]!=i:pa[i]=pa[pa[i]];i=pa[i]
  return i
 def union(i,j):pa[root(i)]=root(j)
 cs=F.clauses(y,g,S)
 for i,j,pos in cs:
  if pos:union(i,j if j>=0 else m)
 bad={root(m)};edges=set()
 for i,j,pos in cs:
  if not pos:
   a,b=root(i),root(j)
   if a==b:bad.add(a)
   else:edges.add(tuple(sorted((a,b))))
 verts={root(i) for i in range(m)}-bad
 edges={e for e in edges if all(i in verts for i in e)}
 adj={i:set() for i in verts}
 for i,j in edges:adj[i].add(j);adj[j].add(i)
 sizes=Counter(root(i) for i in range(m))
 return adj,sizes

def oddcycle5(adj):
 for start in adj:
  def rec(path):
   if len(path)==5:return path if start in adj[path[-1]] else None
   for nxt in adj[path[-1]]:
    if nxt<=start or nxt in path:continue
    if any(nxt in adj[v] for v in path[:-1] if not(len(path)==4 and v==start)):continue
    if len(path)<4 and nxt in adj[start] and len(path)>1:continue
    z=rec(path+[nxt])
    if z:return z
   return None
  z=rec([start])
  if z:return z
 return None

def run():
 rng=Random(181003);count=0;best=(0,None)
 for q in [4,8,16,32]:
  word=W.build(q,q+1)['word'];n=8*q
  for t,g in enumerate(word):
   if g>=n:continue
   S=tuple(sorted(set([q,q+1]+list(word[:t]))))
   for trial in range(20):
    x=poset_source(n,S,rng);y=x[:]
    for r in range(g):y[r::g]=sorted(y[r::g])
    assert all(F.held(x,h) and F.held(y,h) for h in S)
    adj,sz=graph(y,g,S);count+=1
    z=oddcycle5(adj)
    if len(adj)>best[0]:best=(len(adj),dict(q=q,g=g,components=len(adj),edges=sum(map(len,adj.values()))//2,mass=sum(sz[i] for i in adj)))
    if z:
     print(dict(status='ACTUAL_STATIC_C5',q=q,g=g,at=t,S=S,cycle=z,component_sizes=[sz[i]for i in z],output=y),flush=True);return
  print(dict(q=q,cases=count,largest=best),flush=True)
 print(dict(status='NO_C5_OBSERVED_NOT_UPPER',cases=count,largest=best),flush=True)
if __name__=='__main__':run()
