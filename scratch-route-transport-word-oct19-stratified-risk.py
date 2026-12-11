"""Fresh composition-graph diagnostic; no frozen imports/writes."""
from itertools import permutations

def compositions(total,parts,prefix=()):
 if parts==1:yield prefix+(total,);return
 for t in range(total+1):yield from compositions(total-t,parts-1,prefix+(t,))

def counts(z):
 a=[0]
 for j in range(1,len(z)):a.append(a[-1]+1-z[j])
 assert z[0]==2+a[-1]
 return a

def field(z,word):
 q=len(z);a=counts(z);p=list(range(q));f=[0]*q
 for g in word:
  t,s=divmod(g,q)
  e=[a[r]-a[(r-s)%q]-t-int(r<s) for r in range(q)]
  u=[max(0,x) for x in e]
  for marker in range(q):
   if not z[marker]:continue
   r=p[marker];L=int(e[r]>=0);R=int(e[(r+s)%q]>0)
   assert L+R<=1
   f[marker]+=L;p[marker]=(r-s*L+s*R)%q
  a=[a[r]-u[r]+u[(r+s)%q] for r in range(q)]
 return f

def run(q):
 states=list(compositions(q+1,q));index={z:i for i,z in enumerate(states)}
 H=q*(q-1)//2;word=[g for g in range(H,H+q) if g//q<g%q]
 values=[field(z,word) for z in states]
 heights=[sum(counts(z)) for z in states]
 h=[0]*len(states);origin=list(range(len(states)))
 for i in sorted(range(len(states)),key=heights.__getitem__):
  z=states[i]
  for r in range(1,q):
   if not z[r]:continue
   y=list(z);y[r]-=1;y[(r+1)%q]+=1;j=index[tuple(y)]
   v=h[i]+values[i][r]
   if v>h[j]:h[j]=v;origin[j]=origin[i]
 result={}
 for i,z in enumerate(states):
  if not z[0]:continue
  y=list(z);y[0]-=1;y[1]+=1;j=index[tuple(y)]
  R=values[i][0]+h[i]-h[j];k=sum(v>0 for v in z)
  item=(R,sum(v>0 for v in states[origin[i]]),z,states[origin[i]])
  if k not in result or item>result[k]:result[k]=item
 print(dict(q=q,word=word,states=len(states),by_support=result),flush=True)
if __name__=='__main__':
 import sys
 for q in map(int,sys.argv[1:] or ['4','6','8']):run(q)
