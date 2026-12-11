from random import Random
exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
def run(a,word):
 a=a[:];w=0
 for i,j in word:
  if a[i]>a[j]:a[i],a[j]=a[j],a[i];w+=1
 return w
rng=Random(19)
for m in (4,8,16,32,64):
 word=[(i,m+(i^c)) for c in range(m) for i in range(m)];best=0
 for restart in range(4):
  a=rng.sample(range(2*m),2*m);v=run(a,word)
  for t in range(8000):
   i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];b=run(a,word)
   if b>=v or rng.random()<.003:v=b
   else:a[i],a[j]=a[j],a[i]
   best=max(best,v)
 print(m,best,flush=True)
