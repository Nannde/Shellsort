from itertools import product

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
def rev(x,J):return int(f'{x:0{J}b}'[::-1],2)
for m in (2,4,8):
 J=m.bit_length()-1
 order=[]
 for i in sorted(range(m),key=lambda i:rev(i,J)):order.extend((i,m+(i+1)%m))
 pos={v:p for p,v in enumerate(order)};found=None
 for mask in range(1<<(2*m)):
  L={i for i in range(m) if mask>>i&1};R={j for j in range(m) if mask>>(m+j)&1};M=[]
  for g in gray(m):
   c=(g+1)%m
   for i in list(L):
    j=(i+c)%m
    if j in R:L.remove(i);R.remove(j);M.append((i,m+j))
  chords=[sorted((pos[i],pos[j])) for i,j in M]
  if any(a<c<b<d or c<a<d<b for z,(a,b) in enumerate(chords) for c,d in chords[z+1:]):found=mask,M;break
 print(m,found,flush=True)
