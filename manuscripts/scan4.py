from itertools import permutations,combinations
from math import factorial

def inputs(n):
 lens=[len(range(r,n,4)) for r in range(4)]
 # assign rank sets to chains then merge physical positions
 out=[]
 for ass in permutations(range(n)):
  # map ranks to chain labels according positions? easier all permutations filtered 4sorted
  if all(ass[i]<ass[i+4] for i in range(n-4)):out.append(ass)
 return out

def gen4(n):
 # rank-label words with counts chain lengths; assign sorted ranks to each chain
 lens=[len(range(r,n,4)) for r in range(4)];out=[]
 def rec(pos,counts,word):
  if pos==n:
   nxt=[0]*4; x=[0]*n
   for i,c in enumerate(word):x[i]=nxt[c];nxt[c]+=1
   # rank values by chain assignment need choose rank subsets; this only gives chain labels
   out.append(tuple(word));return
  for c in range(4):
   if counts[c]:counts[c]-=1;word.append(c);rec(pos+1,counts,word);word.pop();counts[c]+=1
 rec(0,lens[:],[])
 # chain-label word then every partition ranks among chains required; actual 4sorted perms count multinomial n!/prod lengths!, but rank subsets combinations.
 # enumerate permutations filter for n<=9 simpler
 return [x for x in permutations(range(n)) if all(x[i]<x[i+4] for i in range(n-4))]

def pas(x,q):
 y=list(x);w=c=0
 for i in range(q,len(y)):
  key=y[i];j=i
  while j>=q:
   c+=1
   if y[j-q]<=key:break
   y[j]=y[j-q];j-=q;w+=1
  y[j]=key
 return tuple(y),w,c

def words(n):
 gaps=[q for q in range(1,n) if q%4]
 gaps.remove(1)
 for k in range(len(gaps)+1):
  for p in permutations(gaps,k):yield p+(1,)

def run(n):
 xs=gen4(n);bestw=10**9;bestc=10**9;bw=bc=None;count=0
 for w in words(n):
  mw=mc=0;argw=argc=None
  for x in xs:
   y,ww,cc=x,0,0
   for q in w:y,a,b=pas(y,q);ww+=a;cc+=b
   assert y==tuple(range(n)),(n,w,x,y)
   if ww>mw:mw,argw=ww,x
   if cc>mc:mc,argc=cc,x
  if mw<bestw:bestw,bw=mw,w
  if mc<bestc:bestc,bc=mc,w
  count+=1
 return dict(N=n,inputs=len(xs),words=count,beta_moves=bestw,best_move_word=bw,beta_comparisons=bestc,best_comparison_word=bc)
for n in range(4,10):print(run(n))
