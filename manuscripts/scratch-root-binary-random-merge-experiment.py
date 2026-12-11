from random import Random
def ins(a,g):
 a=list(a);w=0
 for i in range(g,len(a)):
  z=a[i];j=i
  while j>=g and a[j-g]>z:
   a[j]=a[j-g];j-=g;w+=1
  a[j]=z
 return a,w
def rand2(N,rng):
 e=sum((N+1)//2 for _ in [0]); # unused
 even=list(range(0,N,2));odd=list(range(1,N,2))
 bits=[0]*(N)
 # random color word with required counts
 cols=[0]*(len(even))+[1]*(len(odd));rng.shuffle(cols)
 x=[0]*N;a=b=0
 for rank,c in enumerate(cols):
  pos=(even[a] if c==0 else odd[b]); x[pos]=rank
  if c==0:a+=1
  else:b+=1
 return x
def run(N,word,trials=5000):
 rng=Random(4681); sums=[0]*len(word);tot=0
 for _ in range(trials):
  x=rand2(N,rng)
  for j,g in enumerate(word):
   x,w=ins(x,g);sums[j]+=w;tot+=w
 return [s/trials for s in sums],tot/trials
for N in (32,64,128):
 for p in (2,3,4,5,6):
  word=tuple(range(2*p-1,0,-2))
  av,total=run(N,word,2000 if N<100 else 500)
  print(N,p,word,'per',tuple(round(v,2) for v in av),'total',round(total,2),'Nratio',round(total/N,3))

