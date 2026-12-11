"""Fresh all-word Hall-bar fragmentation check; no frozen imports."""
import math,random


def rank_walk(a):
 n=len(a);out=[]
 for v in range(1,n):
  c=sum(x<v for x in a);best=c
  for x in a:
   c+=1 if x>=v else -1;best=min(best,c)
  out.append(best)
 return out


def fragments(profile,h):
 out=[];lo=None
 for v,x in enumerate(profile+[0]):
  if x>=h:
   if lo is None:lo=v
  elif lo is not None:out.append((lo,v));lo=None
 return out


def step(old,new):
 assert all(a>=b for a,b in zip(old,new))
 charge=0.;rdrop=0.;by_h={}
 for h in range(1,max(old,default=0)+1):
  before=fragments(old,h);after=fragments(new,h);cost=drop=0.
  for lo,hi in before:
   children=[(a,b) for a,b in after if lo<=a and b<=hi]
   assert all(b<=hi or a>=hi for a,b in after)
   lengths=[b-a for a,b in children];L=hi-lo;k=L-sum(lengths)
   assert k>=0 and len(lengths)<=k+1
   largest=max(lengths,default=0)
   if lengths:
    assert 2**k*(largest+1)>=L+1
    cost+=sum(math.log(x+1) for x in lengths)-math.log(largest+1)
   drop+=k*math.log(2)-math.log(L+1)+sum(math.log(x+1) for x in lengths)
  assert drop>=-1e-10 and cost<=drop+1e-10
  by_h[h]=(cost,drop);charge+=cost/h;rdrop+=drop/h
 return charge,rdrop,by_h


def check(samples=300,seed=191019):
 rng=random.Random(seed);swaps=profiles=0;maxratio=0.
 for _ in range(samples):
  n=rng.randrange(2,40);a=list(range(n));rng.shuffle(a);p=rank_walk(a)
  initial=sum(sum(math.log(b-a+1) for a,b in fragments(p,h))/h for h in range(1,max(p,default=0)+1))
  cap=math.log(2)*sum(sum(1/h for h in range(1,x+1)) for x in p);fee=initial
  for g in [rng.randrange(1,n) for _ in range(30)]+[1]:
   for i in range(g,n):
    j=i
    while j>=g and a[j-g]>a[j]:
     A,B=a[j-g],a[j];old=p;a[j-g],a[j]=B,A;p=rank_walk(a)
     for v in range(1,n):
      if not B<v<=A:assert p[v-1]==old[v-1]
     fee+=step(old,p)[0];assert fee<=cap+1e-9;swaps+=1;profiles+=1;j-=g
  assert a==list(range(n));maxratio=max(maxratio,fee/cap if cap else 0)
 print(dict(samples=samples,swaps=swaps,profiles=profiles,max_lifetime_logfee_over_initial_cap=maxratio),flush=True)

if __name__=='__main__':check()
