from functools import lru_cache
from itertools import permutations
from random import Random
from pathlib import Path
import json
rng=Random(271129)
@lru_cache(None)
def children(prev):
 h=len(prev);H=2**h;out=[]
 def rec(v,r):
  if v<0:out.append(tuple(r));return
  opts=[H//2] if v==h-1 else [prev[v+1]//2,prev[v+1]//2+H//2]
  for x in opts:
   diff=(3*x-prev[v])%H
   if diff==0 or diff in r[v+1:]:r[v]=x;rec(v-1,r)
  r[v]=0
 rec(h-1,[0]*h)
 return tuple(out)
@lru_cache(None)
def path(h,b):
 start=tuple(2**v for v in range(h));beam={start:(0,(start,))}
 for step in range(1,b):
  candidates={start:(0,(start,)*(step+1))}
  for prev,(score,history) in beam.items():
   for child in children(prev):
    cand=(score+sum(a!=bb for a,bb in zip(prev,child)),history+(child,))
    if child not in candidates or cand>candidates[child]:candidates[child]=cand
  # Deterministic finite beam with unit fallback always retained.
  chosen=sorted(candidates.items(),key=lambda item:(item[1][0],item[1][1]),reverse=True)[:32]
  beam=dict(chosen);beam.setdefault(start,candidates[start])
 return max(beam.values())[1]
stats={'histories':0,'passes':0,'moves':0,'comparisons':0,'scans':0,'parents':0,'dense_tail_checks':0,'seed_finishes':0}
def run(p,H,B):
 h=H.bit_length()-1;b=B.bit_length()-1;C=H*B;n=len(p);assert C>=n;a=list(p)
 tables=path(h,b)
 def do(g,match):
  if g>=n:return 0
  if match:
   for par in (2*g,3*g):
    assert all(a[i]<a[i+par] for i in range(max(0,n-par)));stats['parents']+=1
  used=set();w=0
  for i in range(g,n):
   j=i
   while j>=g:
    stats['comparisons']+=1
    if a[j-g]<a[j]:break
    if match:assert j not in used and j-g not in used
    used|={j,j-g};a[j],a[j-g]=a[j-g],a[j];j-=g;stats['moves']+=1;w+=1
  stats['passes']+=1;stats['scans']+=n-g
  return w
 do(H,False);rows=[]
 # Pay the first unit table honestly by a whole 3-power shadow-free kernel:
 # initial H-held actual state has vacuous C tail, currentrowdouble parents.
 first=tables[0];es=[];mul=1
 while mul*H<C:es.append(mul);mul*=3
 for mul in es[::-1]:
  for v in range(h-1,-1,-1):do(mul*(H+first[v]),True)
 rows.append(0)
 for table in tables[1:]:
  rows.append(sum(do(H+table[v],True) for v in range(h-1,-1,-1)))
 table=tables[-1]
 for v in range(h-1,-1,-1):
  # Direct terminalseed is alreadyheld by the final q1table.
  f=H+table[v];do(f,True);stats['seed_finishes']+=1
  for r in range(1,H):
   if r&-r==2**v:do(H+r,True)
 for g in range(H,n):
  assert all(a[i]<a[i+g] for i in range(n-g));stats['dense_tail_checks']+=1
 do(1,False);assert a==list(range(n))
 stats['histories']+=1
 return rows
for n in range(2,9):
 H=4;B=2
 while H*B<n:B*=2
 for p in permutations(range(n)):run(p,H,B)
for n in (17,33,64,65,128,129,256,512):
 for h in range(2,min(7,n.bit_length())):
  H=2**h;B=2
  while H*B<n:B*=2
  for rep in range(20):
   p=list(range(n));rng.shuffle(p);run(p,H,B)
probe=[]
for h,b in ((3,3),(4,4),(5,5),(6,6)):
 H=2**h;B=2**b;N=H*B;P=[H-1-int(f'{i:0{h}b}'[::-1],2) for i in range(H)]
 p=[B*P[u]+k for k in range(B) for u in range(H)]
 rows=run(p,H,B);probe.append(dict(h=h,b=b,N=N,rows=rows,perkey=sum(rows)/N,tables=path(h,b)))
result=dict(counts=stats,probe=probe)
print(json.dumps(result,indent=2))
Path('scratch-agent-oct27-algebra-global-fixed-clock-table-renewal-audit.json').write_text(json.dumps(result,indent=2)+'\n')
