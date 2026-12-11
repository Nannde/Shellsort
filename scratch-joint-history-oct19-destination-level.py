from random import Random
from math import log
exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])

def price(src,word,m,target):
 a=src[:];events=[]
 for i,j in word:
  if a[i]>a[j]:events.append((i,j,a[i],a[j]));a[i],a[j]=a[j],a[i]
 dest=[0]*(2*m)
 for i,v in enumerate(a):dest[v]=i
 bins=[[0]*m.bit_length() for _ in (0,1)]
 for i,j,A,B in events:
  for k in (A,B):
   side=k>=m;v=j if side else i;d=(v-dest[k])%m
   lev=(d&-d).bit_length()-1 if d else m.bit_length()-1
   bins[side][lev]+=1
 return bins[0][target],bins,len(events)
if __name__=='__main__':
 rng=Random(19)
 for m in (8,16,32,64):
  word=gray_edges(m);record=(0,None)
  for restart in range(5):
   a=rng.sample(range(2*m),2*m);now=price(a,word,m,0)
   for t in range(6000):
    i,j=rng.sample(range(2*m),2);a[i],a[j]=a[j],a[i];b=price(a,word,m,0)
    if b[0]>=now[0] or rng.random()<.003:now=b
    else:a[i],a[j]=a[j],a[i]
    if now[0]>record[0]:record=now[0],(now[1],now[2],a[:])
  print(m,record,flush=True)
