import random,math
rng=random.Random(1)
for U in [1,2,3,5,10]:
 worst=(1e9,None)
 for _ in range(100000):
  a=[rng.randrange(0,10) for _ in range(10)];b=[rng.randrange(0,10) for _ in range(10)]
  if not sum(a) or not sum(b):continue
  a=[x/sum(a) for x in a];b=[x/sum(b) for x in b]
  al=1/(U+1)
  mixa=[(1-al)*x+al*y for x,y in zip(a,b)];mixb=[al*x+(1-al)*y for x,y in zip(a,b)]
  H=lambda p:-sum(x*math.log2(x) for x in p if x)
  gain=H(mixa)+H(mixb)-H(a)-H(b)
  # pair deficiency based totalvariation disjointness
  overlap=sum(min(x,y) for x,y in zip(a,b))
  ratio=U*gain/(2*(1-overlap)) if overlap<1 else 99
  if ratio<worst[0]:worst=(ratio,(gain,overlap))
 print(U,worst)
