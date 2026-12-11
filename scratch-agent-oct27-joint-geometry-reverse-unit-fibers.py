"""One original-input unit witness built through exact reverse pass fibers."""
from itertools import permutations
from collections import Counter
from pathlib import Path
from random import Random
import json

def normalize(word,n):
 seen=set();out=[]
 for g in word:
  if 0<g<n and g not in seen:out.append(g);seen.add(g)
 return out

def eligible(a,g):return [(i,i+g) for i in range(len(a)-g) if a[i]+1==a[i+g]]
def all_matchings(edges):
 def rec(j,used,taken):
  if j==len(edges):yield taken;return
  yield from rec(j+1,used,taken)
  i,k=edges[j]
  if i not in used and k not in used:yield from rec(j+1,used|{i,k},taken+[(i,k)])
 return rec(0,set(),[])

def invert(a,pairs):
 out=list(a)
 for i,j in pairs:assert out[i]+1==out[j];out[i],out[j]=out[j],out[i]
 return tuple(out)
def verify(x,word,planned):
 a=list(x);w=c=scans=0;actual=[]
 for g in word:
  events=[]
  for root in range(g,len(a)):
   j=root
   while j>=g:
    c+=1
    if a[j-g]<a[j]:break
    assert a[j-g]==a[j]+1
    events.append((j-g,j));a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
  actual.append((g,sorted(events)));scans+=max(0,len(a)-g)
 assert actual==[(g,sorted(ps)) for g,ps in planned]
 assert a==list(range(len(a)))
 inv=sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))
 assert w==inv
 return dict(moves=w,comparisons=c,scans=scans)

def exact(word,n):
 reduced=normalize(word,n);states={tuple(range(n)):([])}
 for g in reduced[::-1]:
  nxt={}
  for a,path in states.items():
   for pairs in all_matchings(eligible(a,g)):
    out=invert(a,pairs)
    nxt[out]=[(g,pairs)]+path
  states=nxt
 best=max(states,key=lambda x:sum(x[i]>x[j] for i in range(n) for j in range(i+1,n)))
 # Restore repeats/vacuous actual passes, whose entry orders persist.
 trace=dict(states[best]);seen=set();planned=[]
 for g in word:
  planned.append((g,trace.get(g,[]) if g not in seen else []));seen.add(g)
 fee=verify(best,word,planned)
 return best,fee,len(states)

def greedy(word,n,rng):
 reduced=normalize(word,n);a=tuple(range(n));path=[]
 for g in reduced[::-1]:
  ed=eligible(a,g);rng.shuffle(ed);used=set();pairs=[]
  for i,j in ed:
   if i not in used and j not in used:pairs.append((i,j));used.update((i,j))
  a=invert(a,pairs);path.append((g,pairs))
 trace=dict(path);seen=set();planned=[]
 for g in word:planned.append((g,trace.get(g,[]) if g not in seen else []));seen.add(g)
 return a,verify(a,word,planned)

def main():
 rng=Random(2710734);stats=Counter();rows=[]
 for n in range(2,9):
  words=[list(range(n-1,0,-1)),[1],[n+1,2,1,2,1],[max(1,n//2),3,2,1]]
  for _ in range(12):
   word=list(range(2,n));rng.shuffle(word);words.append(word+[1])
  for w in words:
   x,fee,count=exact(w,n);stats['exact_words']+=1;stats['terminal_unit_sources']+=count
   stats.update(fee)
   # independent exhaustive forward classification of unit-only inputs
   maxw=0;unitcount=0
   for xx in permutations(range(n)):
    a=list(xx);wcount=0;ok=True
    for g in w:
     for root in range(g,n):
      j=root
      while j>=g and a[j-g]>a[j]:
       if a[j-g]!=a[j]+1:ok=False
       a[j-g],a[j]=a[j],a[j-g];wcount+=1;j-=g
    if ok:maxw=max(maxw,wcount);unitcount+=1
   assert maxw==fee['moves'] and unitcount==count
   stats['exhaustive_classification_checks']+=1
 for n in (32,64,128,256,512,1024):
  for kind in ('descending','random'):
   w=list(range(n-1,1,-1))
   if kind=='random':rng.shuffle(w)
   w+=[1]
   best=None
   for _ in range(10):
    x,fee=greedy(w,n,rng)
    if best is None or fee['moves']>best['moves']:best=fee;bestx=x
   rows.append(dict(n=n,kind=kind,**best,input=list(bestx)))
 Path('scratch-agent-oct27-joint-geometry-reverse-unit-fibers-audit.json').write_text(json.dumps(dict(counts=dict(stats),rows=rows),indent=2),encoding='utf-8')
 print(json.dumps(dict(counts=dict(stats),larger=[{k:v for k,v in row.items() if k!='input'} for row in rows])))
if __name__=='__main__':main()
