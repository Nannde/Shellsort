from random import Random

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
def order(n):return {v:t for t,v in enumerate(gray(n))}
def build(h):
 m=h*h;K=h//4;B=h//2;G=order(2*m);blocks=[]
 for a in range(B):
  c=h//2+a
  ls=[a*h+l for l in range(c) if ((c-1-l).bit_count()%2)==0][:K]
  ys=[m+j*h+c for j in range(K)]
  ee=sorted(((G[y-m-x+m-1],x,y) for x in ls for y in ys))
  rows=[];cols=[]
  for _,x,y in ee:
   if x not in rows:rows.append(x)
   if not cols and x==ee[0][1]:pass
  cols=[y for _,x,y in ee if x==rows[0]]
  assert all([y for _,xx,y in ee if xx==x]==cols for x in rows)
  blocks.append((rows,cols))
 return m,blocks,G

def score(h,pi):
 m,bs,G=build(h);keys=[]
 for a,(xs,ys) in enumerate(bs):keys.extend(xs+ys)
 # Only edges touching selected sites can be active: all other sources
 # are LOW and other sinks HIGH. Crossblock numerical feedback stays.
 values={};K=h//4
 for rank,a in enumerate(pi):
  xs,ys=bs[a]
  for t,x in enumerate(xs):values[x]=2*K*rank+K+t
  for s,y in enumerate(ys):values[y]=2*K*rank+K-1-s
 events=sorted((G[y-m-x+m-1],x,y) for xs,_ in bs for x in xs for _,ys in bs for y in ys)
 unit=w=inner=0
 for _,x,y in events:
  if values[x]>values[y]:
   w+=1;unit+=values[x]==values[y]+1
   values[x],values[y]=values[y],values[x]
 return w,unit
if __name__=='__main__':
 rng=Random(19)
 for h in (8,16,32,64):
  p=list(range(h//2));best=(0,0)
  for z in range(100):
   rng.shuffle(p);v=score(h,p);best=max(best,v)
  print(h,h*h,best,'idealinternal',h//2*(h//4)**2,flush=True)
