from fractions import Fraction

def median(B):
 if not B:return ()
 j=len(B)//2;return (B[j],)+median(B[:j])+median(B[j+1:])

def source(q,h):
 a=[r%(h+1) for r in range(q)];counts=a.copy()
 pos=sorted(r+q*j for r in range(q) for j in range(a[r]));start=len(pos)
 for r in range(q):pos.append(r+q*counts[r]);counts[r]+=1
 M=max(counts);seen=set(pos);pos.extend(i for i in range(q*M) if i not in seen)
 x=[0]*len(pos)
 for rank,p in enumerate(pos):x[p]=rank
 return x,start

def run(x,w,first,last):
 a=x.copy();fee=[0]*(last-first)
 for g in w:
  for i in range(g,len(a)):
   j=i
   while j>=g and a[j-g]>a[j]:
    rank=a[j]
    if first<=rank<last:fee[rank-first]+=1
    a[j-g],a[j]=a[j],a[j-g];j-=g
 return Fraction(sum(fee),len(fee)),max(fee)

if __name__=='__main__':
 for q in (8,16,32,64,128):
  for h in (3,7,15,31):
   if h>=q:continue
   C=q*(h+1);H=C//2
   B=tuple(g for g in range(H,H+q) if g//q<g%q)
   x,first=source(q,h)
   assert all(x[i]<x[i+g] for g in (q,q+1) for i in range(len(x)-g))
   assert all(x[i]<x[i+g] for g in range(C,len(x)) for i in range(len(x)-g))
   ans=[]
   for name,w in [('desc',B[::-1]),('median',median(B))]:
    avg,mx=run(x,w,first,first+q);ans.append((name,str(avg),mx))
   print(q,h,len(B),ans,flush=True)
