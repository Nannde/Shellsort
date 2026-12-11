from itertools import product
def ins(x,g):
 a=list(x);w=c=0
 for i in range(g,len(a)):
  z=a[i];j=i
  while j>=g:
   c+=1
   if a[j-g]<z:break
   a[j]=a[j-g];j-=g;w+=1
  a[j]=z
 return tuple(a),w,c
def revblocks(N,H):
 t,r=divmod(N,H)
 return tuple(b*H+v for b in range(t) for v in range(H-1,-1,-1))+tuple(t*H+v for v in range(r-1,-1,-1))
def I(L,g):
 return sum(((L-u+g-1)//g)*((L-u+g-1)//g-1)//2 for u in range(min(g,L)))
for N in range(6,15):
 for length in range(1,5):
  for w in product(range(1,N),repeat=length):
   mn=N;rec=None
   for j,g in enumerate(w):
    if g<mn:
     if mn<N:rec=(j,mn,g)
     mn=g
   if rec is None:continue
   j,H,g=rec;a=revblocks(N,H)
   for h in w[:j]:
    a,u,c=ins(a,h)
    if u: print('prefix',N,w,rec,'h',h,'u',u);raise SystemExit
   a,u,c=ins(a,g);e=(N//H)*I(H,g)+I(N%H,g)
   if u!=e or c!=u+N-g:
    print('bad',N,w,rec,'u,c,e,formula',u,c,e,u+N-g,'x',revblocks(N,H));raise SystemExit
print('ok')

