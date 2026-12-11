from random import Random
R=Random(467)
def ins(x,g):
 a=list(x);w=c=0
 for i in range(g,len(a)):
  z=a[i];j=i
  while j>=g:
   c+=1
   if a[j-g]<z: break
   a[j]=a[j-g];j-=g;w+=1
  a[j]=z
 return tuple(a),w,c
def revblocks(N,H):
 t,r=divmod(N,H)
 return tuple(b*H+v for b in range(t) for v in range(H-1,-1,-1))+tuple(t*H+v for v in range(r-1,-1,-1))
def I(L,g):
 return sum(((L-u+g-1)//g)*((L-u+g-1)//g-1)//2 for u in range(min(g,L)))
cnt={'words':0,'record':0,'record_passes':0,'nonrecord':0,'bad':0}
for N in range(12,181):
 for _ in range(80):
  w=tuple(R.sample(range(1,N),R.randrange(2,min(14,N-1))))
  mn=N;rec=None
  for j,g in enumerate(w):
   if g<mn:
    if mn<N: rec=(j,mn,g)
    mn=g
  cnt['words']+=1
  if rec is None: continue
  j,H,g=rec;cnt['record']+=1
  a=revblocks(N,H)
  for h in w[:j]:
   a,u,c=ins(a,h)
   if u!=0:cnt['bad']+=1
   cnt['record_passes']+=1
  a,u,c=ins(a,g)
  if u!=(N//H)*I(H,g)+I(N%H,g):cnt['bad']+=1
  cnt['nonrecord']+=sum(1 for h in w[j+1:] if h>=H)
print(cnt)
assert cnt['bad']==0

