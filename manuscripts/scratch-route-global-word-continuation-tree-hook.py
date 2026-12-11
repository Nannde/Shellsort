"""Hook product directed potential on exact (q+1,q) plane-tree coordinates."""
from math import log
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('G','scratch-route-global-word-continuation-gray-word.py');G=module_from_spec(s);s.loader.exec_module(G)
s=spec_from_file_location('D','scratch-route-word-selection-direct-quotient.py');D=module_from_spec(s);s.loader.exec_module(D)

def tree_potential(a):
 q=len(a);m=q+1;aa=[0]*m
 for r,h in enumerate(a):
  for j in range(h):aa[(r+q*j)%m]+=1
 z=[1+aa[r+1]-aa[r]for r in range(m-1)]+[aa[0]-aa[-1]]
 assert min(z)>=0 and sum(z)==m-1
 pref=[0]
 for v in z[:-1]:pref.append(pref[-1]+v-1)
 root=min(range(m),key=lambda r:pref[r]);order=[(root+j)%m for j in range(m)]
 stack=[];H=0.
 for j,r in enumerate(order):
  while stack and stack[-1][1]==0:
   begin,_,_=stack.pop();H+=log(j-begin)
  if stack:stack[-1][1]-=1
  stack.append([j,z[r],r])
 while stack:
  begin,_,_=stack.pop();H+=log(m-begin)
 return H

def run(q):
 d=G.build(q);graph=D.direct_quotient((q,q+1),d['word'],q=q,max_states=100000,max_edges=2000000,max_work=None);assert graph['status']=='exact'
 hs=[tree_potential(a)for a in graph['states']]
 for c in(-2,-1,-.5,-.25,.25,.5,1,2):
  rho=max(f+c*(hs[u]-hs[v])for u,v,r,f in graph['edges'])
  print(dict(q=q,states=len(hs),coefficient=c,max_residual=rho,max_marker=max(e[3]for e in graph['edges'])),flush=True)
if __name__=='__main__':
 for q in range(4,11):run(q)
