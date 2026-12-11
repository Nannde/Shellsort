import itertools,math

def src(d,m):
 h=[min(a,d-1-a) for a in range(d)]; pi=sorted(range(d),key=lambda a:(-h[a],a));rank={a:i for i,a in enumerate(pi)}
 return [m*h[a]+rank[a]-a-(m/d)*sum(h) for a in range(d)]
def minassign(v,q):
 d=len(v);best=10**99;bestp=None
 # brute perms d<=9
 for p in itertools.permutations(range(d)):
  # choose t congruent p[a]-a mod d nearest v/q among k range
  ts=[];e=0
  for a,b in enumerate(p):
   base=b-a
   k=round((v[a]/q-base)/d)
   opts=[base+d*(k+z) for z in (-1,0,1)]
   t=min(opts,key=lambda t:(v[a]-q*t)**2);ts.append(t);e+=(v[a]-q*t)**2
  if sum(ts)!=0:continue
  if e<best:best=e;bestp=(p,ts)
 return best,bestp
for d,m in [(4,16),(6,24),(8,32),(8,64)]:
 v=src(d,m)
 for q in [m//2+1,m-1]:
  e,p=minassign(v,q)
  print('d,m,q',d,m,q,'Emin',e,'ratio/q2d3',e/(q*q*d**3),'source',sum(x*x for x in v),'ts',p[1] if p else None)
