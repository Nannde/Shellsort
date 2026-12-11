from random import Random
from itertools import permutations
exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])

def records(src,m,word):
 ms=[matching(src,word,m,k) for k in range(2*m+1)]
 prevL={};prevR={};retiredR=set()
 for k,M in enumerate(ms):
  L={word[t][0]:t for t in M};R={word[t][1]:t for t in M}
  for v,t in L.items():
   if v in prevL:assert t<=prevL[v]
  for v,t in R.items():
   assert v not in retiredR
   if v in prevR:assert t>=prevR[v]
  for v in prevL:
   if src[v]>=k:assert v in L
  retiredR.update(set(prevR)-set(R))
  prevL=L;prevR=R
 return ms
rng=Random(19)
for m in (2,4,8,16):
 for z in range(500):
  word=gray_edges(m)
  if z%2:rng.shuffle(word)
  src=rng.sample(range(2*m),2*m);records(src,m,word)
 print('monotone records checked',m,flush=True)
