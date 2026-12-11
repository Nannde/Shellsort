"""Common-prefix marked pile potentials; numerical probe, no upper theorem."""
import math,random
from scratch_root_median_compression_marker import prefix
from scratch_root_halfband_marker_probe import state_from_chips

def trial(q,z,word,batches):
 a=state_from_chips(z);rs=[r if z[r] else None for r in range(q)]
 outs=[];off=0
 for c,H,L in batches:
  startz=z;startrs=rs.copy();fees=[0]*q
  for g in word[off:off+L]:
   t,s=divmod(g,q);pp=[0]
   for x in z+z:pp.append(pp[-1]+x)
   e=tuple(s-t-(pp[q+r+1]-pp[q+r+1-s]) for r in range(q));u=tuple(max(0,v) for v in e)
   for j,r in enumerate(rs):
    if r is None:continue
    left=int(e[r]>=0);right=int(e[(r+s)%q]>0)
    fees[j]+=left;rs[j]=(r-s*left+s*right)%q
   a=tuple(a[r]-u[r]+u[(r+s)%q] for r in range(q))
   z=(2+a[-1]-a[0],)+tuple(1+a[r-1]-a[r] for r in range(1,q))
  for j,r in enumerate(rs):
   if r is None:continue
   x=startz[startrs[j]];y=z[r];assert x>0 and y>0
   outs.append((fees[j],math.log2(y/x),c,j,x,y))
  off+=L
 return outs
if __name__=='__main__':
 for q in (16,32,64,128,256):
  word,batches,c=prefix(q);rng=random.Random(q);worst=[(-1,None)]*3
  for it in range(100):
   z=[0]*q
   if it<10:z[rng.randrange(q)]=q+1
   else:
    support=rng.sample(range(q),rng.randrange(2,min(q,10)+1))
    for _ in range(q+1):z[rng.choice(support)]+=1
   for row in trial(q,tuple(z),word,batches):
    f,d,*_=row
    for k,v in enumerate((f,f-d,f+d)):
     if v>worst[k][0]:worst[k]=(v,row)
  print(q,worst,flush=True)
