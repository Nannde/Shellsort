"""Unsigned known-digit calibration only; not an all-input prefix bound.

The attempted signed extension fails (e.g. [1,3,0,2]); do not invoke it.
Root's complemented bitreverse tensor is not covered by this unsigned probe.
"""
from itertools import permutations,product
from pathlib import Path
from collections import Counter
import json

def source(pi,sign):
 L=len(pi)
 return [sum((((i>>j)&1)^sign[j])<<pi[j] for j in range(L)) for i in range(1<<L)]
def normalize(pi0,sign0):
 assert not any(sign0), 'Signed digit normalization is outside this probe.'
 pi=list(pi0);sign=list(sign0);word=[];states=[]
 for a in range(len(pi)-1,-1,-1):
  b=pi.index(a);assert b<=a
  if sign[b]:
   word.append((1<<b,'flip',a,b));sign[b]=0;states.append((pi[:],sign[:]))
  if b!=a:
   word.append(((1<<a)-(1<<b),'transpose',a,b))
   pi[a],pi[b]=pi[b],pi[a];sign[a],sign[b]=sign[b],sign[a]
   states.append((pi[:],sign[:]))
 assert pi==list(range(len(pi))) and not any(sign)
 return word,states

def check(pi,sign):
 assert not any(sign), 'Only the unsigned theorem has been verified.'
 L=len(pi);n=1<<L;a=source(pi,sign);word,states=normalize(pi,sign);stats=Counter()
 for (g,kind,high,low),(newpi,newsign) in zip(word,states):
  # Matching is proved from the actual signed digit comparison, not
  # inferred from semigroup parents, which need not hold here.
  used=set();events=[];cc=0
  for root in range(g,n):
   j=root
   while j>=g:
    cc+=1
    if a[j-g]<a[j]:break
    i=j-g
    assert i not in used and j not in used;used.update((i,j))
    if kind=='flip':
     assert (i^(1<<low))==j and (i>>low)&1==0
    else:
     assert (i^(1<<high)^(1<<low))==j
     assert (i>>high)&1==0 and (i>>low)&1==1
    events.append((i,j));a[i],a[j]=a[j],a[i];j-=g
  assert len(events)==n//(2 if kind=='flip' else 4)
  assert a==source(newpi,newsign)
  stats['passes']+=1;stats[kind+'_passes']+=1;stats['moves']+=len(events);stats['comparisons']+=cc;stats['scans']+=n-g
 assert a==list(range(n))
 assert len(word)<=2*L
 return dict(L=L,**stats)
def main():
 rows=[];stats=Counter()
 for L in range(1,8):
  for pi in permutations(range(L)):
   signs=(tuple([0]*L),)
   for sign in signs:
    row=check(pi,sign);stats['unsigned_digit_sources']+=1
    for k,v in row.items():
     if k!='L':stats[k]+=v
 # Unsigned transpose/bitreverse variants, not the signed root tensor.
 for h in range(3,8):
  b=h;pi=list(range(b,b+h))+list(range(b));pi[:h]=pi[:h][::-1]
  sign=[0]*(h+b);row=check(pi,sign);row.update(h=h,b=b);rows.append(row)
 Path('scratch-agent-oct27-joint-geometry-digit-transposition-audit.json').write_text(json.dumps(dict(counts=dict(stats),tensor_rows=rows),indent=2),encoding='utf-8')
 print(json.dumps(dict(counts=dict(stats),tensor_rows=rows)))
if __name__=='__main__':main()
