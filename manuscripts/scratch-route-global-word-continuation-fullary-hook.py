"""Correct local helix frame: internal-node hook of a full arity tree."""
from fractions import Fraction
from math import prod

def tree(z,b):
 d=len(z)
 if min(z)<0 or sum(z)!=b*d+1:raise ValueError('helix chip mass')
 tokens=[];leaf=d
 for r,k in enumerate(z):
  tokens.append((r,b+1))
  for _ in range(k):tokens.append((leaf,0));leaf+=1
 pref=[0]
 for r,degree in tokens[:-1]:pref.append(pref[-1]+degree-1)
 cut=min(range(len(tokens)),key=lambda i:pref[i]);tokens=tokens[cut:]+tokens[:cut]
 children=[[]for _ in range(leaf)];parent=[None]*leaf;stack=[];order=[]
 for r,degree in tokens:
  while stack and stack[-1][1]==0:stack.pop()
  if stack:
   p=stack[-1][0];children[p].append(r);parent[r]=p;stack[-1][1]-=1
  order.append(r);stack.append([r,degree])
 size=[int(r<d)for r in range(leaf)]
 for r in reversed(order):
  if parent[r]is not None:size[parent[r]]+=size[r]
 return dict(d=d,b=b,root=order[0],order=tuple(order),parent=tuple(parent),children=tuple(tuple(k)for k in children),size=tuple(size),hook=prod(size[:d]))

def ratio(t,r):
 d=t['d'];v=(r+1)%d;size=t['size'];s=size[v];last=t['children'][v][-1];h=s-size[last]
 j=t['order'].index(v);leaf=t['order'][j-1];assert leaf>=d
 w=t['parent'][leaf];stop=t['parent'][v]if v!=t['root']else v
 out=Fraction(h,s);path=[]
 while w!=stop:
  path.append(w);out*=Fraction(size[w]+h,size[w]);w=t['parent'][w]
  if w is None:raise AssertionError('splice ancestor path')
 return dict(ratio=out,h=h,s=s,path=tuple(path),v=v)

def compositions(m,n):
 if n==1:yield(m,);return
 for k in range(m+1):
  for rest in compositions(m-k,n-1):yield(k,)+rest

if __name__=='__main__':
 total=0
 for d,b in[(2,1),(3,1),(4,1),(5,1),(6,1),(3,2),(4,2),(3,4),(4,3)]:
  count=0
  for z in compositions(b*d+1,d):
   t=tree(z,b)
   for r,k in enumerate(z):
    if not k:continue
    zz=list(z);zz[r]-=1;zz[(r+1)%d]+=1;u=tree(zz,b);rr=ratio(t,r)
    assert rr['ratio']==Fraction(u['hook'],t['hook'])
    assert rr['ratio']>=Fraction(1,d);count+=1
  total+=count;print(dict(d=d,b=b,exact_edges=count),flush=True)
 print(dict(total_exact_edges=total,scope='fullarity internal-hook splice; no fee domination'))
