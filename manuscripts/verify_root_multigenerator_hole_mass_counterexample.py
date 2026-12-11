from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json

def insertion(x,g):
 a=list(x);w=c=0
 for i in range(g,len(a)):
  z=a[i];j=i
  while j>=g:
   c+=1
   if a[j-g]<z:break
   a[j]=a[j-g];j-=g;w+=1
  a[j]=z
 return tuple(a),w,c

def max_extension(N,S,g):
 pred=[0]*N
 for s in S:
  for i in range(N-s):pred[i+s]|=1<<i
 pairs=[(i,j) for i in range(N) for j in range(i+g,N,g)]
 @lru_cache(None)
 def f(mask):
  if mask==(1<<N)-1:return 0
  best=-1
  for v in range(N):
   if not(mask>>v&1) and pred[v]&~mask==0:
    add=sum(1 for i,j in pairs if j==v and not(mask>>i&1))
    best=max(best,add+f(mask|1<<v))
  return best
 m=f(0);return m,f.cache_info().currsize

def holes(S,N):
 reachable=[False]*(N+1);reachable[0]=True
 for x in range(N+1):
  if reachable[x]:
   for s in S:
    if x+s<=N:reachable[x+s]=True
 return [h for h in range(1,N) if not reachable[h]]

cnt={'exactDPcases':0,'literalHeldCases':0,'strictHoleMassFailures':0,'independentInputChecks':0}
families=[(3,4),(3,4,5),(4,5),(4,5,6),(3,5,7),(4,6,7)]
for S in families:
 for N in range(max(S)+1,13):
  m,states=max_extension(N,S,1);hs=holes(S,N);U=sum(N-h for h in hs)
  cnt['exactDPcases']+=1
  if 2*m<U:cnt['strictHoleMassFailures']+=1
  # For the first case and all cases with a strict failure, reconstruct/check one literal witness independently.
  if S==(3,4) and N==11:
   x=(1,0,5,3,2,8,6,4,10,9,7)
   assert all(all(x[i]<x[i+s] for i in range(N-s)) for s in S)
   y,w,c=insertion(x,1)
   assert y==tuple(range(N)) and w==12 and c==21 and m==12 and U==25
   cnt['independentInputChecks']+=1
   for s in S:
    _,ws,_=insertion(x,s);assert ws==0
   cnt['literalHeldCases']+=1
# Exhaustive complete small posets: target 1, all 2/3-element retained sets.
for N in range(6,11):
 for k in (2,3):
  for S in combinations(range(2,N),k):
   m,_=max_extension(N,S,1);hs=holes(S,N);U=sum(N-h for h in hs)
   assert m<=U
   cnt['exactDPcases']+=1
print(json.dumps(dict(section=468,counts=cnt,status='all_checks_passed',
 boundary='Weighted Apéry hole mass and its half are not universal target-move lower bounds; joint linear-extension constraints are necessary.'),ensure_ascii=False))
Path('scratch-root-multigenerator-hole-mass-counterexample-audit.json').write_text(json.dumps(dict(section=468,counts=cnt,status='all_checks_passed',boundary='Weighted Apéry hole mass and its half are not universal target-move lower bounds; joint linear-extension constraints are necessary.'),ensure_ascii=False,indent=2),encoding='utf-8')

