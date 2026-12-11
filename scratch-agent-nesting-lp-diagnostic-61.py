
from itertools import combinations,product
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog

def solve(n,qs,physical=True,pairs=False):
 h=2;ch=[tuple(range(r,n,h)) for r in range(h)];S={0}
 for d in range(1,n):
  if any(d-q in S for q in qs):S.add(d)
 arcs=[(i,j) for i in range(n) for j in range(i+1,n) if j-i in S]
 postS=S.copy()
 for d in range(1,n):
  if d-2 in postS:postS.add(d)
 postarc=[(i,j) for i in range(n) for j in range(i+1,n) if j-i in postS]
 os=[]
 for c in ch:
  aa=c[::2];bb=c[1::2];lst=[]
  for ap in combinations(range(len(c)),len(aa)):
   sa=set(ap);a=iter(aa);b=iter(bb);o=tuple(next(a) if j in sa else next(b) for j in range(len(c)))
   if any(o.index(u)>o.index(v) for u,v in arcs if u in c and v in c):continue
   r=sum(o.index(u)>o.index(v) for i,u in enumerate(c) for v in c[i+1:]);lst.append((o,r))
  os.append(lst)
 es=[]
 for t in range(1,n):
  for s,u in product(range(len(os[0])),range(len(os[1]))):
   for k in range(len(ch[0])+1):
    l=t-k
    if l<0 or l>len(ch[1]):continue
    lo=frozenset(os[0][s][0][:k]+os[1][u][0][:l])
    if any(v in lo and a not in lo for a,v in arcs):continue
    ph=frozenset(ch[0][:k]+ch[1][:l])
    if any(v in ph and a not in ph for a,v in postarc):continue
    es.append((t,s,u,k,l,lo,ph,len(ph^set(range(t)))))
 N=len(es);off=[N,N+len(os[0])];nn=N+sum(map(len,os));obj=[-2*e[-1] for e in es]+[-r for seq in os for _,r in seq];A=[];rhs=[]
 for c in range(2):
  row=[0]*nn
  for j in range(off[c],off[c]+len(os[c])):row[j]=1
  A.append(row);rhs.append(1)
 for t in range(1,n):
  for c in range(2):
   for o in range(len(os[c])):
    row=[int(e[0]==t and e[c+1]==o) for e in es]+[0]*(nn-N);row[off[c]+o]=-1;A.append(row);rhs.append(0)
 B=[]
 for t in range(1,n-1):
  for tok in range(n):
   B.append([(int(e[0]==t)-int(e[0]==t+1))*int(tok in e[5]) for e in es]+[0]*(nn-N))
   if physical:B.append([(int(e[0]==t)-int(e[0]==t+1))*int(tok in e[6]) for e in es]+[0]*(nn-N))
  if pairs:
   for a,b in combinations(range(n),2):
    B.append([(int(e[0]==t)-int(e[0]==t+1))*int(a in e[5] and b in e[5]) for e in es]+[0]*(nn-N))
    B.append([(int(e[0]==t+1)-int(e[0]==t))*int(a not in e[5] and b not in e[5]) for e in es]+[0]*(nn-N))
 from scipy.sparse import csr_matrix
 res=linprog(obj,A_ub=csr_matrix(B),b_ub=np.zeros(len(B)),A_eq=csr_matrix(A),b_eq=np.array(rhs),bounds=(0,None),method='highs')
 true=0;wit=None
 alloc=[]
 for aa in combinations(range(n),len(ch[0])):
  bb=tuple(sorted(set(range(n))-set(aa)));y=[0]*n
  for c,rs in zip(ch,[aa,bb]):
   for i,v in zip(c,rs):y[i]=v
  alloc.append((aa,bb,sum(abs(v-i) for i,v in enumerate(y))))
 for oc,oe in product(os[0],os[1]):
  for aa,bb,F in alloc:
   x=[0]*n
   for seq,rs in [(oc[0],aa),(oe[0],bb)]:
    for tok,v in zip(seq,rs):x[tok]=v
   if any(x[a]>x[v] for a,v in arcs):continue
   val=oc[1]+oe[1]+2*F
   if val>true:true=val;wit=tuple(x)
 print(n,qs,'pairs',pairs,'physical',physical,'entries',N,'LP',-res.fun,'true',true,'gap',-res.fun-true,flush=True)
 if -res.fun>true+1e-7:
  print('localorders',os,'actualwitness',wit,flush=True)
  rows=[(e,Fraction(float(v)).limit_denominator(10000)) for e,v in zip(es,res.x) if v>1e-8]
  for e,v in rows:print(e,v,flush=True)
  return rows,os,true
 return None
if __name__=='__main__':
 for n,qs in [(6,[4]),(7,[4]),(8,[4]),(9,[4]),(10,[4]),(9,[8,6,4]),(10,[9,8,7,6,5,4])]:
  out=solve(n,qs)
  if out:break
