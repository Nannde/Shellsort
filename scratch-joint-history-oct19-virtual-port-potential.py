exec(open('scratch-joint-history-oct19-stable-sweep.py').read().split("if __name__")[0])
from random import Random
from math import log
import json

def potential(src,m):
 word=gray_edges(m);a=src[:];moves=[]
 for i,j in word:
  if a[i]>a[j]:moves.append((i,j,a[i],a[j]));a[i],a[j]=a[j],a[i]
 # Sum a fixed dyadic hierarchy's true output displaced sets, retaining
 # saturated nodes by treating all matching edges beyond deadline as ports.
 out=a;pos=[0]*(2*m)
 for v,k in enumerate(out):pos[k]=v
 ms=[matching(src,word,m,k) for k in range(2*m+1)];P=[]
 for k,mat in enumerate(ms):
  # Matching-prefix boundary of each active actual component.
  cuts=[]
  for t in range(m.bit_length()):
   deadline=(1<<t)*m
   ports={v for edge in mat if edge>=deadline for v in word[edge]}
   used={v for edge in mat for v in word[edge]}
   ports.update(v for v in range(m) if src[v]>=k and v not in used)
   ports.update(v for v in range(m,2*m) if src[v]<k and v not in used)
   cuts.append(ports)
  # Individual leaf distance to a local prefix-port; no mixing population.
  H=0
  for t,ports in enumerate(cuts):
   size=1<<t;mod=m>>t
   counts={}
   for v in ports:
    r=v%mod if v<m else (v-m-1)%mod
    counts[r]=counts.get(r,0)+1
   H+=sum(log(1+c) for c in counts.values())
  P.append(H)
 return max((len(ms[k]^ms[k+1])+P[k+1]-P[k],k) for k in range(2*m)),P
for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
 src=json.loads(line.split('source=')[1]);print(len(src)//2,potential(src,len(src)//2)[0],flush=True)
