"""Plane-tree coordinates using held anchor m=q+1; exploratory marker observations."""
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('G','scratch-route-global-word-continuation-gray-word.py');G=module_from_spec(s);s.loader.exec_module(G)

def tree_observe(a,p):
 q=len(a);m=q+1;aa=[0]*m
 for r,h in enumerate(a):
  for j in range(h):aa[(r+q*j)%m]+=1
 z=[1+aa[(r+1)%m]-aa[r]for r in range(m-1)]+[aa[0]-aa[-1]]
 assert min(z)>=0 and sum(z)==m-1
 pref=[0]
 for v in z[:-1]:pref.append(pref[-1]+v-1)
 root=min(range(m),key=lambda r:pref[r]);order=[(root+j)%m for j in range(m)]
 kids=[[]for _ in z];parent=[None]*m;depth=[0]*m;stack=[];end=[0]*m
 for j,r in enumerate(order):
  while stack and stack[-1][1]==0:
   v,_=stack.pop();end[v]=j
  if stack:
   pa=stack[-1][0];kids[pa].append(r);parent[r]=pa;depth[r]=depth[pa]+1;stack[-1][1]-=1
  stack.append([r,z[r]])
 while stack:
  v,_=stack.pop();end[v]=m
 idx={r:j for j,r in enumerate(order)};size=[end[r]-idx[r]for r in range(m)]
 r=p%m;assert z[r]>=1
 return dict(r=r,degree=z[r],depth=depth[r],size=size[r],lastchildsize=size[kids[r][-1]],root=root)

def run(z):
 q=len(z);d=G.build(q);word=d['word'];a=[0]
 for r in range(1,q):a.append(a[-1]+1-z[r])
 lo=min(a);a=[x-lo for x in a];r=32;p=r+q*a[r]
 for step,g in enumerate(word):
  t,s=divmod(g,q);e=[a[j]-a[(j-s)%q]-t-int(j<s)for j in range(q)];u=[max(0,x)for x in e];b=[a[j]-u[j]+u[(j+s)%q]for j in range(q)]
  left=e[r]>=0;right=e[(r+s)%q]>0;assert not(left and right)
  if left or right:
   before=tree_observe(a,p);pp=p+g*(right-left);after=tree_observe(b,pp)
   print(dict(g=g,direction='L'if left else'R',before=before,after=after),flush=True)
   p=pp;r=p%q
  a=b
if __name__=='__main__':
 q=256;z=[0]*q
 for r,h in[(0,2),(4,2),(8,9),(16,14),(22,1),(30,2),(32,27),(47,1),(64,60),(69,1),(77,1),(90,1),(106,1),(128,128),(136,1),(145,1),(146,1),(160,1),(227,2),(254,1)]:z[r]=h
 run(z)
