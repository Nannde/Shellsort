from itertools import permutations
from random import Random
from pathlib import Path
import json
r=Random(271127)
stats={'histories':0,'passes':0,'moves':0,'comparisons':0,'scans':0,'parents':0,'final_seed_orders':0}
def run(p,H,B,c_top):
 n=len(p);C=H*B;a=list(p);assert C>=n
 def do(g,match):
  if g>=n:return 0
  if match:
   for parent in (2*g,3*g):
    assert all(a[i]<a[i+parent] for i in range(max(0,n-parent)))
    stats['parents']+=1
  w=0;used=set()
  for i in range(g,n):
   j=i
   while j>=g:
    stats['comparisons']+=1
    if a[j-g]<a[j]:break
    if match:assert j not in used and j-g not in used
    used|={j,j-g};a[j],a[j-g]=a[j-g],a[j];j-=g;stats['moves']+=1;w+=1
  stats['passes']+=1;stats['scans']+=n-g
  return w
 do(H,False);c=c_top%H;rows=[];rr=Random(H*1000+B)
 qs=[2**j+1 for j in range(B.bit_length()-2,-1,-1)]+[1]
 for qi,q in enumerate(qs):
  if qi:
   shift=rr.randrange(1,H.bit_length())
   multiplier=3 if q==1 else 3-2**shift
   c=c*pow(multiplier,-1,H)%H
  row=0
  for v in range(H.bit_length()-2,-1,-1):
   g=q*H+(c*2**v)%H;row+=do(g,True)
  rows.append(row)
 for v in range(H.bit_length()-1):
  f=H+(c*2**v)%H
  assert all(a[i]<a[i+f] for i in range(max(0,n-f)));stats['final_seed_orders']+=1
 stats['histories']+=1
 return rows
for n in range(2,9):
 H=4;B=2
 while H*B<n:B*=2
 for p in permutations(range(n)):run(p,H,B,3)
for n in (17,33,64,65,128,129,256,512):
 for h in range(2,min(7,n.bit_length())):
  H=2**h;B=2
  while H*B<n:B*=2
  for rep in range(20):
   p=list(range(n));r.shuffle(p);run(p,H,B,2*rep+1)
tensor=[]
for h,b in ((3,3),(4,4),(5,5),(6,6),(7,7),(8,8),(5,10),(10,5)):
 H=2**h;B=2**b;n=H*B
 P=[H-1-int(f'{i:0{h}b}'[::-1],2) for i in range(H)]
 p=[B*P[u]+k for k in range(B) for u in range(H)]
 rows=run(p,H,B,3)
 tensor.append(dict(h=h,b=b,N=n,rows=rows,total=sum(rows),perkey=sum(rows)/n))
result=dict(counts=stats,tensor=tensor)
print(json.dumps(result,indent=2))
Path('scratch-agent-oct27-algebra-global-multiparent-seed-audit.json').write_text(json.dumps(result,indent=2)+'\n')
