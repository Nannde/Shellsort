"""Exact rank-interval budget for each viable numeric inverse component."""
from itertools import permutations
from importlib.util import spec_from_file_location,module_from_spec
from random import Random

def load(n,p):
 s=spec_from_file_location(n,p);m=module_from_spec(s);s.loader.exec_module(m);return m
F=load('F','scratch_root_inverse_matching_2cnf.py')

def check(y,g,S):
 m=len(y)-g;pa=list(range(m+1))
 def root(i):
  while pa[i]!=i:pa[i]=pa[pa[i]];i=pa[i]
  return i
 def union(i,j):pa[root(i)]=root(j)
 cs=F.clauses(y,g,S)
 for i,j,pos in cs:
  if pos:union(i,j if j>=0 else m)
 groups={}
 for i in range(m):groups.setdefault(root(i),set()).add(i)
 count=nontrivial=0;min_slack=None
 for C in groups.values():
  if not F.allows(C,cs):continue
  endpoints=[v for i in C for v in (y[i],y[i+g])]
  assert len(set(endpoints))==2*len(C)
  delta=sum(y[i+g]-y[i]for i in C);H=delta-len(C)
  assert H>=2*len(C)-2,(y,g,S,C,delta)
  edges={tuple(sorted((i,j))) for i,j,pos in cs if pos and j>=0 and i in C and j in C and i!=j}
  degree={i:0 for i in C}
  for i,j in edges:
   assert y[i]<y[j]<y[i+g]<y[j+g],(y,g,S,C,i,j)
   degree[i]+=1;degree[j]+=1
  assert all(degree[i]<=y[i+g]-y[i]-1 for i in C)
  assert H>=2*len(edges)
  beta=len(edges)-len(C)+1
  assert beta>=0 and len(C)==1+H/2-(beta+(H-2*len(edges))/2)
  # Connected union with positive integer overlap, independently check.
  intervals=sorted((y[i],y[i+g])for i in C);end=intervals[0][1]
  for a,b in intervals[1:]:assert a<end;end=max(end,b)
  count+=1;nontrivial+=len(C)>1
  slack=H-2*len(C)+2;min_slack=slack if min_slack is None else min(min_slack,slack)
 return count,nontrivial,min_slack
if __name__=='__main__':
 cases=components=nontrivial=0;rng=Random(181112)
 for n in range(2,8):
  for y in permutations(range(n)):
   for g in range(1,n):
    if not F.held(y,g):continue
    available=[R for R in range(1,n)if R!=g and F.held(y,R)]
    for S in [available, rng.sample(available,min(2,len(available)))]:
     a,b,c=check(y,g,S);cases+=1;components+=a;nontrivial+=b
  print(dict(n=n,cases=cases,viablecomponents=components,nontrivial=nontrivial),flush=True)
 for n in range(8,101,2):
  y=[1,0]+list(range(2,n-2))+[n-1,n-2]
  a,b,c=check(y,3,[2,6,9]);cases+=1;components+=a;nontrivial+=b
  assert c==0,(n,c)
 print(dict(status='PASS',cases=cases,viablecomponents=components,nontrivial=nontrivial,sharp_bulk_sizes=47),flush=True)
