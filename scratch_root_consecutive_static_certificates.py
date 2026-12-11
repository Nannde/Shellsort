"""Static exact potentials for consecutive sortedness, generated from rational cycle means."""
from collections import deque
from fractions import Fraction
from pathlib import Path
import hashlib,json

def graph(k):
 p=k+1;states=[(0,)*k];ix={states[0]:0};edges=[];j=0
 while j<len(states):
  a=states[j]
  for r in range(k):
   b=list(a);b[r]+=1
   if any(b[(s+p)%k]>b[s]+(s+p)//k for s in range(k)):continue
   lo=min(b);b=tuple(x-lo for x in b)
   if b not in ix:ix[b]=len(states);states.append(b)
   cost=sum(max(0,a[t]-a[r]-(t<r)) for t in range(k) if t!=r)
   edges.append((j,ix[b],r,cost))
  j+=1
 return states,edges

def certificate(k):
 states,edges=graph(k);rate=Fraction(k*k-1,6);P,D=rate.numerator,rate.denominator
 h=[0]*len(states)
 for it in range(len(states)):
  changed=False
  for a,b,r,w in edges:
   new=h[a]+D*w-P
   if h[b]<new:h[b]=new;changed=True
  if not changed:break
 assert not changed
 assert all(D*w<=P+h[b]-h[a] for a,b,r,w in edges)
 correction=[]
 for rem in range(k):
  state=tuple(int(r<rem) for r in range(k));lo=min(state);state=tuple(v-lo for v in state)
  correction.append(h[states.index(state)]-h[0])
 return dict(k=k,states=len(states),edges=len(edges),numerator=P,denominator=D,
             terminal_corrections=correction,
             potentials=[dict(state=a,h=b) for a,b in zip(states,h)])
if __name__=='__main__':
 out=dict(scope='Exact static certificates only for listed fixed k; all-k upper not asserted.',
          certificates=[certificate(k) for k in range(2,8)])
 Path('scratch-root-consecutive-static-certificates.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print(json.dumps([{k:v for k,v in c.items() if k!='potentials'} for c in out['certificates']]))
