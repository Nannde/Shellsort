"""Minimal actual Gray interval: literal special seeds, true matching general gates."""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
from random import Random
from scratch_root_oct27_gray_residue_record_compiler import gray_rank

def rawpass(a,g):
 ev=[];C=0
 for root in range(g,len(a)):
  j=root
  while j>=g:
   C+=1
   if a[j-g]<a[j]:break
   ev.append((j-g,j,a[j-g],a[j]));a[j-g],a[j]=a[j],a[j-g];j-=g
 return ev,C

def held(a,g):return all(a[i]<a[i+g] for i in range(max(0,len(a)-g)))
def run(source,H):
 n=len(source);a=list(source);stats=Counter()
 # Original H-sorting acquisition retained and charged explicitly.
 ev,C=rawpass(a,H);stats['prefixW']+=len(ev);stats['prefixC']+=C;stats['prefixScans']+=max(0,n-H)
 stats['prefixPasses']+=1
 for g in sorted(range(H+1,min(2*H,n)),key=lambda g:gray_rank(g,2*H)):
  r=g-H;special=(r==3*(r&-r) or r==H//2)
  if not special:
   assert held(a,2*g) and held(a,3*g)
   stats['general_parent_checks']+=2
  ev,C=rawpass(a,g)
  kind='special' if special else 'general'
  stats[kind+'W']+=len(ev);stats[kind+'C']+=C;stats[kind+'Scans']+=n-g;stats[kind+'Passes']+=1
  if not special:
   sites=[x for e in ev for x in e[:2]];assert len(sites)==len(set(sites))
   assert 2*len(ev)<=n
  assert held(a,H)
 assert all(held(a,g) for g in range(H,n))
 assert stats['generalC']<=stats['generalW']+stats['generalScans']
 assert stats['specialC']<=stats['specialW']+stats['specialScans']
 return dict(n=n,H=H,**stats)
def main():
 counts=Counter();rows=[]
 for n in range(2,9):
  for x in permutations(range(n)):
   for H in (1,2,4,8):
    if H<n:rows.append(run(x,H))
 counts['exhaustive_histories']=len(rows)
 rng=Random(2710732)
 for n in (17,33,64,65,128,129,256,512):
  for H in (2,4,8,16,32,64):
   if H<n:
    for _ in range(3):
     x=list(range(n));rng.shuffle(x);rows.append(run(x,H))
 for row in rows:counts.update({k:v for k,v in row.items() if k not in ('n','H')})
 Path('scratch-agent-oct27-joint-geometry-minimal-gray-interval-audit.json').write_text(json.dumps(dict(histories=len(rows),counts=dict(counts),rows=rows[-150:]),indent=2),encoding='utf-8')
 print(json.dumps(dict(histories=len(rows),**counts)))
if __name__=='__main__':main()
