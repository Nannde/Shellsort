"""Exact directed hook ratios on the swapped-anchor plane-tree frame.

Pure research module. The identity below has a structural splice proof;
finite checks only validate representation/gauge, not the Gray-fee bridge.
"""
from fractions import Fraction
from math import prod

def from_counts(a):
 q=len(a);m=q+1;aa=[0]*m
 for r,h in enumerate(a):
  for j in range(h):aa[(r+q*j)%m]+=1
 z=tuple([1+aa[r+1]-aa[r]for r in range(m-1)]+[aa[0]-aa[-1]])
 return from_chips(z)

def from_chips(z):
 m=len(z)
 if min(z)<0 or sum(z)!=m-1:raise ValueError('plane-tree chips have mass m-1')
 pref=[0]
 for v in z[:-1]:pref.append(pref[-1]+v-1)
 root=min(range(m),key=lambda r:pref[r]);order=tuple((root+j)%m for j in range(m))
 kids=[[]for _ in z];parent=[None]*m;stack=[];end=[0]*m
 for j,r in enumerate(order):
  while stack and stack[-1][1]==0:
   v,_=stack.pop();end[v]=j
  if stack:
   pa=stack[-1][0];kids[pa].append(r);parent[r]=pa;stack[-1][1]-=1
  stack.append([r,z[r]])
 while stack:
  v,_=stack.pop();end[v]=m
 idx={r:j for j,r in enumerate(order)};size=tuple(end[r]-idx[r]for r in range(m))
 assert all(size[r]>=1 for r in range(m)) and size[root]==m
 return dict(m=m,chips=tuple(z),root=root,order=order,parent=tuple(parent),
             children=tuple(tuple(k)for k in kids),size=size,hook=prod(size))

def rank_edge_ratio(tree,r):
 m=tree['m'];z=tree['chips'];size=tree['size']
 if not z[r]:raise ValueError('rank edge needs an outgoing chip')
 last=tree['children'][r][-1];h=size[r]-size[last]
 ratio=Fraction(h,size[r]);u=(r-1)%m;stop=tree['parent'][r]if r!=tree['root']else r;path=[]
 while u!=stop:
  path.append(u);ratio*=Fraction(size[u]+h,size[u]);u=tree['parent'][u]
  if u is None:raise AssertionError('predecessor chain misses rank-edge parent')
 return dict(ratio=ratio,remaining_size=h,shrinking_size=size[r],growing_path=tuple(path))

if __name__=='__main__':
 from importlib.util import spec_from_file_location,module_from_spec
 s=spec_from_file_location('D','scratch-route-word-selection-direct-quotient.py');D=module_from_spec(s);s.loader.exec_module(D)
 for q in range(2,10):
  graph=D.direct_quotient((q,q+1),(),q=q,max_states=100000,max_edges=2000000,max_work=None)
  trees=[from_counts(a)for a in graph['states']];n=0
  for u,v,r,f in graph['edges']:
   a=graph['states'][u];rr=(r+q*a[r])%(q+1);d=rank_edge_ratio(trees[u],rr)
   assert d['ratio']==Fraction(trees[v]['hook'],trees[u]['hook'])
   assert d['ratio']>=Fraction(1,q+1);n+=1
  print(dict(q=q,states=len(trees),all_rank_edges_checked=n,identity='exact rational hook ratio and directed lower bound'),flush=True)
