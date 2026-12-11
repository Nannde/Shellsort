import itertools

def p(x,g,seen):
 for i in range(g,len(x)):
  z=i
  while z>=g and x[z-g]>x[z]:
   pair=(x[z-g],x[z])
   if pair in seen:return pair
   seen.add(pair);x[z-g],x[z]=x[z],x[z-g];z-=g
for n in range(3,8):
 for word in itertools.product(range(1,n),repeat=4):
  for source in itertools.permutations(range(n)):
   x=list(source);seen=set()
   for g in word:
    z=p(x,g,seen)
    if z:print('repeat',n,source,word,z);raise SystemExit
print('none')
