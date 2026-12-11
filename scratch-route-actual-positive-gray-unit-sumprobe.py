exec(open('scratch-route-actual-positive-gray-unit-mixed-probe.py').read().split('rng=Random')[0])
import itertools
for m in [2,4]:
 es=gates(m);repeat=0;wit=None
 for src in itertools.permutations(range(2*m)):
  a=list(src);pairs=[];unit=True
  for i,j in es:
   if a[i]>a[j]:
    if a[i]!=a[j]+1:unit=False;break
    pairs.append((i,j-m));a[i],a[j]=a[j],a[i]
  if not unit:continue
  sums=[(i+j)%m for i,j in pairs]
  if len(sums)!=len(set(sums)):
   repeat+=1;wit=(src,pairs,sums);break
 print(m,repeat,wit)
