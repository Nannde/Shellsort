from itertools import permutations
from random import Random
from pathlib import Path
import json
r=Random(271017)
stats={'histories':0,'bands':0,'passes':0,'moves':0,'comparisons':0,'scans':0,'parents':0,'transport_orders':0,'dense_tail_orders':0}
def run(p,H,B,A,seed):
 n=len(p);a=list(p);C=H*B;assert C>=n
 # Construct fixed dictionaries before data use.
 rr=Random(seed)
 stages=[]
 for v in range(H.bit_length()-2,-1,-1):
  d=2**v;res=[x for x in range(1,H) if x&-x==d]
  f=H+rr.choice(res);rr.shuffle(res)
  gs=[];q=1
  while q<B:gs.append(q);q*=A
  req=[(x,[q*H+x for q in gs[::-1]]) for x in res]
  stages.append((v,f,req))
 def do(g,match):
  if g>=n:return
  if match:
   for parent in (2*g,3*g):
    assert all(a[i]<a[i+parent] for i in range(max(0,n-parent)))
    stats['parents']+=1
  used=set()
  for i in range(g,n):
   j=i
   while j>=g:
    stats['comparisons']+=1
    if a[j-g]<a[j]:break
    if match:assert j not in used and j-g not in used
    used|={j,j-g};a[j],a[j-g]=a[j-g],a[j];j-=g;stats['moves']+=1
  stats['passes']+=1;stats['scans']+=n-g
 do(H,False)
 for v,f,req in stages:
  seq=[];g=f
  while g<C:seq.append(g);g*=3
  for g in seq[::-1]:do(g,True)
  allg=[g for residue,gs in req for g in gs]
  for step,g in enumerate(allg):
   for h in allg[step+1:]:
    for parent in (g+h,2*g+h):
     assert all(a[i]<a[i+parent] for i in range(max(0,n-parent)))
     stats['transport_orders']+=1
   do(g,True)
 for g in range(H,n):
  assert all(a[i]<a[i+g] for i in range(n-g));stats['dense_tail_orders']+=1
 stats['histories']+=1;stats['bands']+=1
for n in range(2,9):
 H=4;B=2
 while H*B<n:B*=2
 for p in permutations(range(n)):run(p,H,B,8,seed=n)
for n in (17,33,64,65,128,129,256,512):
 for h in range(2,min(7,n.bit_length())):
  H=2**h;B=2
  while H*B<n:B*=2
  for rep in range(20):
   p=list(range(n));r.shuffle(p);run(p,H,B,8,seed=rep*100+n)
print(json.dumps(stats,indent=2))
Path('scratch-agent-oct27-algebra-global-free-valuation-seeds-audit.json').write_text(json.dumps(stats,indent=2)+'\n')
