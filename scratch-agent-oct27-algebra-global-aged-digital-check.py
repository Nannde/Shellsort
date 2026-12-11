import random,math,heapq,json
from pathlib import Path
r=random.Random(2701027)
counts={'tables':0,'residues':0,'refreshes':0,'conductor_checks':0}
for B in range(2,8):
 for t in range(1,5):
  K=B**t
  if K>2500:continue
  for rep in range(25):
   aa=[]
   for j in range(t):
    c=r.randrange(1,6*K)
    while math.gcd(c,B)!=1:c+=1
    aa.append(B**j*c)
   def certificate(aa):
    ww=[]
    for z in range(K):
     value=0
     for j,a in enumerate(aa):
      choices=[n for n in range(B) if (z-value-n*a)%(B**(j+1))==0]
      assert len(choices)==1
      value+=choices[0]*a
     assert value%K==z
     ww.append(value)
    assert len(set(x%K for x in ww))==K
    W=(B-1)*sum(aa)
    assert max(ww)==W
    assert max(0,W-K+1)>=0
    # Actual Apéry Dijkstra is independent of the digit representation.
    dist=[10**30]*K;dist[0]=0;pq=[(0,0)]
    while pq:
     v,z=heapq.heappop(pq)
     if v!=dist[z]:continue
     for a in aa:
      zz=(z+a)%K
      if v+a<dist[zz]:
       dist[zz]=v+a;heapq.heappush(pq,(v+a,zz))
    assert all(a<=w for a,w in zip(dist,ww))
    actual=max(dist)-K+1
    assert actual<=max(0,W-K+1)
    counts['residues']+=K;counts['conductor_checks']+=1
    return W
   old=certificate(aa)
   bb=aa[:]
   js=r.sample(range(t),r.randrange(t+1))
   for j in js:
    c=r.randrange(1,6*K)
    while math.gcd(c,B)!=1:c+=1
    bb[j]=B**j*c
   new=certificate(bb)
   assert new-old==(B-1)*sum(bb[j]-aa[j] for j in js)
   counts['tables']+=1;counts['refreshes']+=len(js)
def envelope(K,ages,selected=()):
 t=K.bit_length()-1
 aa=[min(ages[j],K) + 2**j if j in selected else ages[j]+2**j for j in range(t)]
 ww=[min(2**(j-i)*aa[i] for i in range(j+1)) for j in range(t)]
 return ww,sum(ww)-K+1,aa

def best_batch(K,ages):
 t=K.bit_length()-1
 inherited=[x-2**j for j,x in enumerate(envelope(K,ages)[0])]
 # state(last,count) stores cost up to but EXCLUDING last's segment.
 states={(-1,0):(0,())}
 best={}
 for last in range(-1,t):
  for count in range(t+1):
   if (last,count) not in states:continue
   old,chosen=states[last,count]
   for nxt in range(last+1,t+1):
    lo=0 if last==-1 else last
    segment=sum(2**j+(inherited[j] if last==-1 else min(inherited[j],2**(j-last)*K)) for j in range(lo,nxt))
    cost=old+segment
    if nxt==t:
     cand=(cost-K+1,chosen)
     if count not in best or cand<best[count]:best[count]=cand
    else:
     cand=(cost,chosen+(nxt,));key=(nxt,count+1)
     if key not in states or cand<states[key]:states[key]=cand
 return best

counts['mixed_age_tables']=0;counts['exact_envelope_apery']=0;counts['optimizer_checks']=0
for t in range(1,10):
 K=2**t
 for rep in range(60):
  ages=[K*2**r.randrange(0,8) for j in range(t)]
  ww,conductor,aa=envelope(K,ages)
  assert all(ww[j+1]<=2*ww[j] and (2*ww[j]-ww[j+1])%K==0 for j in range(t-1))
  dd=[10**30]*K;dd[0]=0;pq=[(0,0)]
  while pq:
   value,z=heapq.heappop(pq)
   if value!=dd[z]:continue
   for a in aa:
    zz=(z+a)%K
    if value+a<dd[zz]:dd[zz]=value+a;heapq.heappush(pq,(value+a,zz))
  rectangular={sum(ww[j] for j in range(t) if mask>>j&1)%K:sum(ww[j] for j in range(t) if mask>>j&1) for mask in range(K)}
  assert all(dd[z]==rectangular[z] for z in range(K))
  assert max(dd)-K+1==conductor
  counts['exact_envelope_apery']+=1
  dp=best_batch(K,ages)
  exhaustive={}
  for mask in range(K):
   chosen=tuple(j for j in range(t) if mask>>j&1)
   value=envelope(K,ages,chosen)[1]
   cand=(value,chosen);cnt=len(chosen)
   if cnt not in exhaustive or cand<exhaustive[cnt]:exhaustive[cnt]=cand
  assert dp==exhaustive
  counts['mixed_age_tables']+=1;counts['optimizer_checks']+=K
print(json.dumps(counts,indent=2))
Path('scratch-agent-oct27-algebra-global-aged-digital-audit.json').write_text(json.dumps(counts,indent=2)+'\n')
