from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from itertools import permutations
from collections import Counter

def transitions(G,g):
 q=G['q'];index={(G['states'][u],r):ei for ei,(u,v,r,w) in enumerate(G['edges'])};out=[]
 for u,v,r,_ in G['edges']:
  a=G['states'][u];B={s+q*j for s in range(q) for j in range(a[s])};z=r+q*a[r]
  w=z//g-sum(p<z and (z-p)%g==0 for p in B)
  groups=Counter(p%g for p in B);z=z%g+g*groups[z%g]
  counts=[0]*q
  for s,k in groups.items():
   for j in range(k):counts[(s+g*j)%q]+=1
  common=min(counts);b=tuple(t-common for t in counts);z-=q*common;rr=z%q
  assert z==rr+q*b[rr]
  out.append((index[(b,rr)],w))
 return out

def price_one_dual(G,fees,passes=300):
 h=[0]*len(G['states'])
 for step in range(passes):
  change=False
  for (u,v,r,_),w in zip(G['edges'],fees):
   z=h[u]+w-1
   if z>h[v]:h[v]=z;change=True
  if not change:return dict(status='EXACT_PRICE_ONE_DUAL',steps=step+1,potential=h)
 return dict(status='UNKNOWN',steps=passes)

if __name__=='__main__':
 for q in range(3,9):
  c=q*(q-1);H=c//2;reach={0}
  for z in range(1,c+q+1):
   if z-q in reach or z-q-1 in reach:reach.add(z)
  basis=tuple(g for g in range(H,H+q) if g not in reach)
  G=graph_at_modulus((q,q+1),(),max_states=15000,max_work=100000000)
  T={g:transitions(G,g) for g in basis};best=None
  for word in permutations(basis):
   fees=[0]*len(G['edges']);cur=list(range(len(fees)))
   for g in word:
    cur2=[]
    for i,e in enumerate(cur):
     f,w=T[g][e];fees[i]+=w;cur2.append(f)
    cur=cur2
   key=(max(fees),sum(fees))
   if best is None or key<best[0]:best=(key,word,fees)
  key,word,fees=best;dual=price_one_dual(G,fees)
  print(dict(q=q,basis=basis,bestword=word,maxmarker=key[0],price_one_status=dual['status'],dualsteps=dual['steps']),flush=True)
