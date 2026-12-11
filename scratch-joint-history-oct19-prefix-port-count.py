from random import Random
from math import log

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
def outputmap(m,xs,ys):
 L=set(xs);R=set(ys);chosen=[]
 for g in gray(m):
  c=(g+1)%m
  for i in list(L):
   j=(i+c)%m
   if j in R:L.remove(i);R.remove(j);chosen.append((i,j))
 return chosen,L,R
# Every fixed residue-prefix subtree ends with only one active polarity;
# measure the number of distinct partial matching ports over its actual
# threshold sweep, vs size, to avoid a new free logarithm.
rng=Random(19)
for m in (8,16,32):
 best=0;bp=None
 for _ in range(500):
  src=rng.sample(range(2*m),2*m);count=0
  for depth in range(m.bit_length()):
   mod=m>>depth
   for residue in range(mod):
    xs=[i for i in range(m) if i%mod==residue];ys=[j for j in range(m) if j%mod==(residue+1)%mod]
    # full prefix matching partners for this cluster change with rank;
    # total appearances of an edge can greatly exceed cluster size.
    H=set()
    for k in range(2*m+1):
     M,_,_=outputmap(m,[i for i in xs if src[i]>=k],[j for j in ys if src[m+j]<k]);H.update(M)
    count+=len(H)
  if count>best:best=count;bp=src
 print(m,best,'overmlog',best/(m*(m.bit_length()-1)),flush=True)
