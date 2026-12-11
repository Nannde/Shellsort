"""Exact Hall-strand future-volume stock; fresh module, no frozen imports."""
import math,random,argparse

def atoms(l,r):
 q=len(l);n=2*q;vals=sorted(l+r);prev=0;birth=[];death=[]
 for rank,v in enumerate(vals):
  cut=math.nextafter(v,math.inf)
  a=0;b=sum(x<cut for x in r);best=b
  for i in range(q):a+=l[i]>=cut;b-=r[i]<cut;best=min(best,a+b)
  if best>prev:birth.append(rank)
  if best<prev:death.append(rank)
  prev=best
 return birth,death

def volume(b,n):
 dp=[1]+[0]*len(b)
 for x in range(n):
  for k in range(len(b),0,-1):
   if x>=b[k-1]:dp[k]+=dp[k-1]
 return sum(dp)

def potential(l,r):
 b,d=atoms(l,r);n=len(l)+len(r)
 return math.log(volume(b,n))+math.log(volume(sorted(n-1-x for x in d),n))

def atoms_positions(L,R):
 sites=sorted(set(L)|set(R));ix={x:i for i,x in enumerate(sites)};m=len(sites);size=m+1
 start=[0];a=0
 for x in sites:a+=x in L;start.append(a)
 tree=[0]*(4*size);lazy=[0]*(4*size)
 def build(k,lo,hi):
  if lo==hi:tree[k]=start[lo];return
  mid=(lo+hi)//2;build(2*k,lo,mid);build(2*k+1,mid+1,hi);tree[k]=min(tree[2*k],tree[2*k+1])
 def add(k,lo,hi,a,b,d):
  if a<=lo and hi<=b:tree[k]+=d;lazy[k]+=d;return
  mid=(lo+hi)//2
  if a<=mid:add(2*k,lo,mid,a,b,d)
  if b>mid:add(2*k+1,mid+1,hi,a,b,d)
  tree[k]=lazy[k]+min(tree[2*k],tree[2*k+1])
 build(1,0,m);birth=[];death=[];prev=0
 keys=sorted([(v,0,p) for p,v in L.items()]+[(v,1,j) for j,v in R.items()])
 for rank,(v,role,p) in enumerate(keys):
  a=ix[p]
  if role:add(1,0,m,0,a,1)
  else:add(1,0,m,a+1,m,-1)
  nu=tree[1]
  if nu>prev:birth.append(rank)
  if nu<prev:death.append(rank)
  prev=nu
 return birth,death

def component_potential_positions(L,R):
 vertices=[(0,p) for p in L]+[(1,j) for j in R];idx={v:i for i,v in enumerate(vertices)};parent=list(range(len(vertices)))
 def find(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 active=set()
 for p,a in L.items():
  for j,b in R.items():
   if p<=j and a>b:
    x=idx[0,p];y=idx[1,j];parent[find(x)]=find(y);active.update((x,y))
 groups={}
 for v in active:groups.setdefault(find(v),[]).append(vertices[v])
 out=0
 for vv in groups.values():
  l={p:L[p] for role,p in vv if role==0};r={j:R[j] for role,j in vv if role==1};b,d=atoms_positions(l,r);n=len(vv)
  out+=math.log(volume(b,n))+math.log(volume(sorted(n-1-x for x in d),n))
 return out

def component_potential(l,r):
 return component_potential_positions(dict(enumerate(l)),dict(enumerate(r)))

def color(l,r,d):
 ll=l[:];rr=r[:];w=0
 for i in range(len(l)-d):
  j=i+d
  if l[i]>r[j]:ll[i],rr[j]=r[j],l[i];w+=1
 return ll,rr,w

def examine(q,samples,seed):
 rng=random.Random(seed);mn=math.inf;worst=None
 for _ in range(samples):
  z=rng.sample(range(2*q),2*q);l=[min(z[i],z[q+i]) for i in range(q)];r=[max(z[i],z[q+i]) for i in range(q)]
  p=potential(l,r);G=E=0
  for d in range(1,q):
   ll,rr,w=color(l,r,d);z=potential(ll,rr);assert z<=p+1e-10;G+=p-z;E+=w
  if E and G/E<mn:mn=G/E;worst=dict(l=l,r=r,p=p,G=G,E=E)
 return dict(q=q,samples=samples,minratio=mn,worst=worst)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('q',type=int);ap.add_argument('--samples',type=int,default=100)
 a=ap.parse_args();print(examine(a.q,a.samples,817+a.q),flush=True)
