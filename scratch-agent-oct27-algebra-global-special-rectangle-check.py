from itertools import permutations
from random import Random
from pathlib import Path
import json
r=Random(270109)
stats={'histories':0,'passes':0,'moves':0,'comparisons':0,'scans':0,'parent_checks':0,'terminal_orders':0}
def one(p,H,B):
 n=len(p);C=H*B;a=list(p)
 # Actual entry, not a free original state: acquireH with complete insertion.
 def run(g,matching):
  if g>=n:return
  if matching:
   for h in (2*g,3*g):
    assert all(a[i]<a[i+h] for i in range(max(0,n-h)))
    stats['parent_checks']+=1
  used=set()
  for i in range(g,n):
   j=i
   while j>=g:
    stats['comparisons']+=1
    if a[j-g]<a[j]:break
    if matching:assert j not in used and j-g not in used
    used|={j,j-g};a[j],a[j-g]=a[j-g],a[j];stats['moves']+=1;j-=g
  stats['passes']+=1;stats['scans']+=n-g
 run(H,False)
 # For this finite checkerC>=n provides the actual old tail vacuously.
 assert C>=n
 e=3*H//2;es=[]
 while e<C:es.append(e);e*=3
 for e in es[::-1]:run(e,True)
 for q in (2**j for j in range(B.bit_length()-2,-1,-1)):
  for v in range(H.bit_length()-3,-1,-1):run(q*H+3*2**v,True)
 for v in range(H.bit_length()-2):
  s=H+3*2**v
  for q in range(1,B):
   g=q*H+3*2**v
   assert all(a[i]<a[i+g] for i in range(max(0,n-g)))
   stats['terminal_orders']+=1
 stats['histories']+=1
for n in range(2,9):
 H=4;B=1
 while H*B<n:B*=2
 if B<2:B=2
 for p in permutations(range(n)):one(p,H,B)
for n in (17,33,64,65,128,129,256,512):
 for h in range(2,min(7,n.bit_length())):
  H=2**h;B=2
  while H*B<n:B*=2
  for rep in range(20):
   p=list(range(n));r.shuffle(p);one(p,H,B)
print(json.dumps(stats,indent=2))
Path('scratch-agent-oct27-algebra-global-special-rectangle-audit.json').write_text(json.dumps(stats,indent=2)+'\n')
