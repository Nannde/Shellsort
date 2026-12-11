"""Read-only literal Shellsort cost and exact divisibility normalizer."""
from collections import namedtuple
Cost=namedtuple("Cost","W C B")
def run(x,word):
 a=list(x);W=C=B=0
 for g in word:
  if g<=0:raise ValueError("positive gaps required")
  B+=max(0,len(a)-g)
  for i in range(g,len(a)):
   j=i
   while j>=g:
    C+=1
    if a[j-g]<a[j]:break
    a[j-g],a[j]=a[j],a[j-g];W+=1;j-=g
 return tuple(a),Cost(W,C,B)
def normalize(word):
 """Remove repeats then move each gap before its proper divisors.
 Each elementary move has a pointwise W,C nonincrease proof.
 """
 w=list(dict.fromkeys(word)); trace=[]
 if any(g<=0 for g in w):raise ValueError("positive gaps required")
 for h in sorted(w,reverse=True):
  at=w.index(h)
  earlier=[i for i,g in enumerate(w[:at]) if h%g==0]
  if earlier:
   target=min(earlier);before=tuple(w)
   w.pop(at);w.insert(target,h)
   trace.append((h,before,tuple(w)))
 assert all(w.index(h)<w.index(g) for h in w for g in w if h>g and h%g==0)
 return tuple(w),trace
