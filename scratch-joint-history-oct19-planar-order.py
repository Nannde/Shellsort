from itertools import combinations
import z3

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
for m in (2,4,8):
 rank={v:t for t,v in enumerate(gray(m))};p=[z3.Int(f'p{m}_{i}') for i in range(2*m)];s=z3.Solver();s.set(timeout=10000);s.add(z3.Distinct(p),p[0]==0,*[z3.And(v>=0,v<2*m) for v in p])
 def between(a,b,c):return z3.If(a<c,z3.And(a<b,b<c),z3.Or(a<b,b<c))
 for xs in combinations(range(m),2):
  for ys in combinations(range(m),2):
   es=sorted((rank[(j-i-1)%m],i,m+j) for i in xs for j in ys);_,a,b=es[0];c=next(i for i in xs if i!=a);d=next(m+j for j in ys if m+j!=b)
   s.add(between(p[a],p[c],p[b])==between(p[a],p[d],p[b]))
 r=s.check();print(m,r,flush=True)
 if r==z3.sat:
  md=s.model();print(sorted(range(2*m),key=lambda v:md[p[v]].as_long()),flush=True)
