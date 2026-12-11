from random import Random
exec(open('scratch-joint-history-oct19-protected-ferrers.py').read().split("if __name__")[0])
for m in (4,8,16):
 rng=Random(m);best=0
 for t in range(1000):
  src=rng.sample(range(2*m),2*m);a=src[:];sp={}
  for i,j in gates(m):
   if a[i]>a[j]:sp[i,j]=(a[j],a[i]);a[i],a[j]=a[j],a[i]
  missing=[]
  for i in range(m):
   for j in range(m,2*m):
    if max(a[i],src[j])<min(src[i],a[j]) and (i,j) not in sp:missing.append((i,j))
  best=max(best,len(missing))
 print(m,best,flush=True)
