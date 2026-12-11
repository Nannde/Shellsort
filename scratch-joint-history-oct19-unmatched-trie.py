exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
from math import log
rng=Random(19)
for m in (8,16,32):
 worst=(0,None)
 for trial in range(500):
  src=rng.sample(range(2*m),2*m);word=gray_edges(m)
  # For each prefix of chronological gate times and each initial rank,
  # record partial-matching unmatched-source survivor count per residue.
  ms=[matching(src,word,m,k) for k in range(m+1)]
  U=[]
  for k,M in enumerate(ms):
   used={v for t in M for v in word[t]}
   U.append({i for i in range(m) if src[i]>=k and i not in used})
  assert all(U[k+1]<U[k] for k in range(m))
  # Each rank change has a specific dying output leaf; grouping events
  # by deepest common dyadic prefix with that leaf is the tested charge.
  bins=[0]*(m.bit_length())
  for k in range(m):
   death=next(iter(U[k]-U[k+1]));diff=ms[k]^ms[k+1]
   for t in diff:
    i,j=word[t];j-=m
    d=(i-death)%m
    level=(d & -d).bit_length()-1 if d else m.bit_length()-1
    bins[level]+=1
  ratio=max(bins)/m
  if ratio>worst[0]:worst=ratio,(bins,src)
 print(m,worst[0],worst[1][0],flush=True)
