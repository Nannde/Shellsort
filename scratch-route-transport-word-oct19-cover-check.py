"""Fresh literal checks for CV1--CV2; no frozen imports or audit writes."""
from itertools import permutations
from random import Random

def held(a,g): return all(a[i]<a[i+g] for i in range(len(a)-g))
def round_blocks(a,b):
 out=[None]*len(a)
 for lo in range(0,len(a),b):
  places=[i for i,v in enumerate(a) if lo<=v<lo+b]
  for value,i in zip(range(lo,min(lo+b,len(a))),places):out[i]=value
 return out

def cost(a,word):
 a=list(a);w=c=0
 for g in word:
  for i in range(g,len(a)):
   j=i
   while j>=g:
    c+=1
    if a[j-g]<a[j]:break
    a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
 return w,c

def kendall(x,y):
 p=[0]*len(x)
 for a,b in zip(x,y):p[a]=b
 return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))

rng=Random(261019);references=histories=0
for n in range(1,8):
 for x in permutations(range(n)):
  old=[g for g in range(1,n) if held(x,g)]
  for b in range(1,n+1):
   y=round_blocks(x,b); k=kendall(x,y)
   assert all(held(y,g) for g in old)
   assert 2*k<=n*(b-1)
   for word in ([1],list(range(n-1,0,-1)),[rng.randrange(1,n+2) for _ in range(6)]):
    wx,cx=cost(x,word);wy,cy=cost(y,word)
    assert abs(wx-wy)<=k and abs(cx-cy)<=k
    histories+=1
   references+=1
print(dict(references=references,wholeword_histories=histories,status='passed'))
