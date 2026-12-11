"""Literal underload marker trace for a Gray paid prefix; no bound claim."""
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('G','scratch-route-global-word-continuation-gray-word.py');G=module_from_spec(s);s.loader.exec_module(G)

def trace(z):
 q=len(z);d=G.build(q);word=d['word'];a=[0]
 for r in range(1,q):a.append(a[-1]+1-z[r])
 m=min(a);a=[x-m for x in a];tau=sum(a)
 ids=[r for r in range(q)if z[r]];pos=ids[:];fees=[0]*len(ids);paths=[[]for _ in ids]
 bi=0
 for step,g in enumerate(word):
  while step>=d['batches'][bi][3]:bi+=1
  t,s=divmod(g,q);e=[a[r]-a[(r-s)%q]-t-int(r<s)for r in range(q)];u=[max(0,x)for x in e]
  zz=[2+a[-1]-a[0]]+[1+a[r-1]-a[r]for r in range(1,q)]
  for j,r in enumerate(pos):
   left=e[r]>=0;right=e[(r+s)%q]>0;assert not(left and right)
   if left or right:
    p=r+q*a[r];paths[j].append((bi,g,'L'if left else'R',r,p-tau,zz[r],e[r],e[(r+s)%q]))
   fees[j]+=left;pos[j]=(r-s*left+s*right)%q
  a=[a[r]-u[r]+u[(r+s)%q]for r in range(q)]
 j=max(range(len(ids)),key=lambda j:fees[j]);return dict(q=q,fee=fees[j],initial_marker=ids[j],events=paths[j])
if __name__=='__main__':
 q=256;z=[0]*q
 for r,m in[(0,2),(4,2),(8,9),(16,14),(22,1),(30,2),(32,27),(47,1),(64,60),(69,1),(77,1),(90,1),(106,1),(128,128),(136,1),(145,1),(146,1),(160,1),(227,2),(254,1)]:z[r]=m
 print(trace(z))
