
"""Exact audit of a combined singleton-token/physical-nesting merge-flow gap.
Uses only the Python standard library, and never an LP/SDP optimizer.
"""
import json
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

def main():
 data=json.loads(Path(__file__).with_name('scratch-agent-combined-nesting-gap-D10-61.json').read_text(encoding='utf-8'))
 n=data['D'];h=data['h'];chs=data['chains'];qs=data['prefix'];local=data['local_orders']
 S={0}
 for d in range(1,n):
  if any(d-q in S for q in qs):S.add(d)
 P=[(i,j) for i in range(n) for j in range(i+1,n) if j-i in S]
 Sp={0}
 for d in range(1,n):
  if any(d-q in Sp for q in qs+[h]):Sp.add(d)
 post=[(i,j) for i in range(n) for j in range(i+1,n) if j-i in Sp]
 laws=defaultdict(list)
 for row in data['rows']:laws[row['t']].append((row,F(row['numerator'],row['denominator'])))
 expected_orders=None;previous_tokens=[F(0)]*n;previous_physical=[F(0)]*n;H=[];pair_violation=None
 pairprev={pair:F(0) for pair in combinations(range(n),2)}
 for t in range(1,n):
  law=laws[t];assert sum(p for _,p in law)==1
  tokens=[F(0)]*n;physical=[F(0)]*n;ords=[defaultdict(F) for _ in chs];ham=F(0)
  lowpairs={pair:F(0) for pair in pairprev}
  for row,p in law:
   choices=row['orders'];cuts=row['cuts'];lo=set();ph=set();edges=P[:]
   for c,(o,k) in enumerate(zip(choices,cuts)):
    seq=local[c][o]['tokens'];assert len(seq)==len(chs[c]) and set(seq)==set(chs[c])
    assert list(chs[c][::2])==[v for v in seq if v in chs[c][::2]]
    assert list(chs[c][1::2])==[v for v in seq if v in chs[c][1::2]]
    assert local[c][o]['reward']==sum(seq.index(a)>seq.index(b) for j,a in enumerate(chs[c]) for b in chs[c][j+1:])
    lo.update(seq[:k]);ph.update(chs[c][:k]);ords[c][o]+=p
    edges.extend((a,b) for j,a in enumerate(seq) for b in seq[j+1:])
   assert lo==set(row['low']) and ph==set(row['physical']) and len(lo)==len(ph)==t
   assert not any(b in lo and a not in lo for a,b in P)
   assert not any(b in ph and a not in ph for a,b in post)
   # All local orders and fixed history are simultaneously acyclic.
   indeg=[0]*n;adj=[[] for _ in range(n)]
   for a,b in set(edges):indeg[b]+=1;adj[a].append(b)
   stack=[i for i in range(n) if indeg[i]==0];seen=[]
   while stack:
    a=stack.pop();seen.append(a)
    for b in adj[a]:
     indeg[b]-=1
     if not indeg[b]:stack.append(b)
   assert len(seen)==n
   assert row['hamming']==len(ph^set(range(t)))
   ham+=p*row['hamming']
   for v in lo:tokens[v]+=p
   for v in ph:physical[v]+=p
   for pair in lowpairs:
    if all(v in lo for v in pair):lowpairs[pair]+=p
  if expected_orders is None:expected_orders=ords
  else:assert ords==expected_orders
  assert all(a<=b for a,b in zip(previous_tokens,tokens)),('token',t)
  assert all(a<=b for a,b in zip(previous_physical,physical)),('physical',t)
  if pair_violation is None:
   for pair in lowpairs:
    if lowpairs[pair]<pairprev[pair]:pair_violation=(t-1,t,pair,pairprev[pair],lowpairs[pair]);break
  pairprev=lowpairs
  previous_tokens=tokens;previous_physical=physical;H.append(ham)
 R=sum(p*local[c][o]['reward'] for c,marg in enumerate(expected_orders) for o,p in marg.items())
 assert R==F(16,5) and sum(H)==F(122,5) and R+2*sum(H)==52
 # These threshold laws are genuine joint distributions of complete cut vectors,
 # so their height moments are mixtures of rank-one matrices and PSD without numerics.
 # Verify full histogram identities and first/second moments exactly.
 moment_entries=0
 for t,law in laws.items():
  hist=[[F(0)]*(len(c)+1) for c in chs];theta=[F(0)]*n
  for row,p in law:
   for r,k in enumerate(row['cuts']):hist[r][k]+=p
   for i in row['physical']:theta[i]+=p
  for r,c in enumerate(chs):
   pp=[1-theta[c[0]]]+[theta[a]-theta[b] for a,b in zip(c,c[1:])]+[theta[c[-1]]]
   assert pp==hist[r]
   assert sum(j*j*p for j,p in enumerate(pp))==sum((2*j+1)*theta[i] for j,i in enumerate(c))
   moment_entries+=len(pp)
 # Enumerate every linear extension of the REAL prefix history P, not local choices.
 pred=[0]*n
 for a,b in P:pred[b]|=1<<a
 count=0;best=-1;attainer=None;rank=[0]*n;reward_maxF={};reward_counts=defaultdict(int)
 def rec(mask,t):
  nonlocal count,best,attainer
  if t==n:
   count+=1;y=rank[:];reward=0
   for c in chs:
    vals=[rank[i] for i in c]
    reward+=sum(a>b for j,a in enumerate(vals) for b in vals[j+1:])
    for i,v in zip(c,sorted(vals)):y[i]=v
   footrule=sum(abs(v-i) for i,v in enumerate(y))
   reward_counts[reward]+=1;reward_maxF[reward]=max(footrule,reward_maxF.get(reward,-1))
   obj=reward+2*footrule
   if obj>best:best=obj;attainer=rank[:]
   return
  for u in range(n):
   if not(mask>>u&1) and pred[u]&mask==pred[u]:rank[u]=t;rec(mask|(1<<u),t+1)
 rec(0,0)
 assert count==106290 and best==51
 assert reward_maxF=={0:24,1:24,2:24,3:24,4:22,5:22}
 assert dict(reward_counts)=={0:3621,1:21847,2:42949,3:31195,4:6030,5:648}
 print('Exact rational relaxed witness:',len(data['rows']),'rows; R=',R,'H=',H,'objective=',52)
 print('All shared orders, token/physical nesting, fixed/pre/post arcs, global-cycle acyclicity and histograms verified.')
 print('True joint maximum:',best,'over',count,'compatible actual assignments; attainer',attainer)
 print('Actual reward/footrule frontier:',sorted(reward_maxF.items()),'assignment counts:',dict(reward_counts))
 print('Optional stronger both-low pair nesting violation:',pair_violation)
if __name__=='__main__':main()
