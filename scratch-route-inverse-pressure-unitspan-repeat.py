from itertools import permutations,product

def replay(p,word):
 p=list(p);pairs=[]
 for g in word:
  for i in range(g,len(p)):
   j=i
   while j>=g and p[j-g]>p[j]:
    if p[j-g]==p[j]+1:pairs.append((p[j],g))
    p[j-g],p[j]=p[j],p[j-g];j-=g
 return pairs
found=False
for n in range(3,7):
 for p in permutations(range(n)):
  for w in product(range(1,n),repeat=3):
   ev=replay(p,w);ids=[x[0]for x in ev]
   if len(ids)!=len(set(ids)):
    print(dict(n=n,p=p,word=w,unitspan_events=ev),flush=True);found=True;break
  if found:break
 if found:break
