"""Full physical-residue Gray priority, filtered to actual paid holes.

For power-of-two q, recursion's first half consists of genuinely even
physical gaps. It retains the helix parameter; no move upper asserted.
"""
from importlib.util import spec_from_file_location,module_from_spec
s=spec_from_file_location('G','scratch-route-global-word-continuation-gray-word.py');G=module_from_spec(s);s.loader.exec_module(G)

def build(q,exponent=1.35):
 w=[r*(q+1)for r in range(q)];c=q*(q-1);word=[];batches=[]
 order=G.reflected_indices(q)
 while c>q**exponent:
  H=(c+1)//2;byres={g%q:g for g in range(H,H+q)if g<w[g%q]}
  batch=[byres[r]for r in order if r in byres];start=len(word)
  for g in batch:
   assert 2*g>=w[2*g%q]and 3*g>=w[3*g%q]
   w=[min(w[r],g+w[(r-g)%q])for r in range(q)];word.append(g)
  nc=max(w)-q+1;assert nc<=H;batches.append((c,nc,start,len(word)));c=nc
 return dict(q=q,word=tuple(word),batches=tuple(batches),conductor=c,apery=tuple(w))

def marked(z,word):
 q=len(z);a=[0]
 for r in range(1,q):a.append(a[-1]+1-z[r])
 pos=[r for r in range(q)if z[r]];fees=[0]*len(pos)
 for g in word:
  t,s=divmod(g,q);e=[a[r]-a[(r-s)%q]-t-int(r<s)for r in range(q)];u=[max(0,x)for x in e]
  for j,r in enumerate(pos):
   L=e[r]>=0;R=e[(r+s)%q]>0;assert not(L and R);fees[j]+=L;pos[j]=(r-s*L+s*R)%q
  a=[a[r]-u[r]+u[(r+s)%q]for r in range(q)]
 return max(fees)

if __name__=='__main__':
 from random import Random
 rng=Random(261017)
 for q in(16,32,64,128,256,512):
  words={name:api(q)['word']for name,api in[('holegray',G.build),('resgray',build)]}
  best={name:0 for name in words}
  for trial in range(40):
   z=[0]*q
   if trial<8:
    m=1
    while m<q:z[((q-m)if trial%2 else m)^trial]+=m;m*=2
    z[trial]+=2
   else:
    support=rng.sample(range(q),rng.randrange(1,min(q,15)))
    for _ in range(q+1):z[rng.choice(support)]+=1
   for name,word in words.items():best[name]=max(best[name],marked(z,word))
  print(dict(q=q,passes=len(words['resgray']),maxmarkers=best),flush=True)
