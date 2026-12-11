"""Finite real credit transport at zero-footrule swaps of a radix phase.
Diagnostic only: no amortized upper inferred.
"""
import importlib.util,random,json

def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
R=load('R','scratch-route-global-positive-radix-window.py');L=load('L','scratch-route-inverse-pressure-checkpoint-hook-lp.py')
def linear_extension(q,N,rng):
 deps=[0]*N;succ=[[]for _ in range(N)]
 for i in range(N):
  for g in(q,q+1):
   if i+g<N:succ[i].append(i+g);deps[i+g]+=1
 ready=[i for i in range(N)if deps[i]==0];x=[0]*N
 for rank in range(N):
  k=rng.randrange(len(ready));i=ready.pop(k);x[i]=rank
  for j in succ[i]:
   deps[j]-=1
   if deps[j]==0:ready.append(j)
 return x
def path(q,B,N,seed):
 rng=random.Random(seed);x=linear_extension(q,N,rng);C=R.build(q,q+1,B);events=[];bank=[]
 for phase in C['phases']:
  before=len(events)
  for t in range(phase['start'],phase['end']):
   g=C['word'][t]
   for j0 in range(g,N):
    j=j0
    while j>=g and x[j-g]>x[j]:
     i=j-g;A=x[i];D=x[j];length=max(0,min(j,A)-max(i,D));sign='+'if j<=D else'-'if A<=i else'central'
     if length==0:assert sign!='central'
     events.append((t,g,i,j,A,D,length,sign));x[i],x[j]=D,A;j=i
  bank.append((before,len(events)))
 assert all(x[i]<x[i+g]for g in range(2*(q+1),3*q+2)for i in range(max(0,N-g)))
 rows=[]
 for a,b in bank:
  E=events[a:b];zero=[e for e in E if e[6]==0];Nones=[]
  for sign in('+','-'):
   Z=[e for e in zero if e[7]==sign];keycount={};edges={};inflow={};outflow={}
   for t,g,i,j,A,D,length,_ in Z:
    u,v=(A,D)if sign=='+'else(D,A);outflow[u]=outflow.get(u,0)+g;inflow[v]=inflow.get(v,0)+g;edges[(u,v)]=edges.get((u,v),0)+1;keycount[D]=keycount.get(D,0)+1
   Nones.append(dict(sign=sign,zero_swaps=len(Z),unique_rankpairs=len(edges),max_pair_repeat=max(edges.values(),default=0),max_key_smaller_fee=max(keycount.values(),default=0),total_credit=sum(outflow.values())))
  rows.append(dict(total=len(E),zero=len(zero),transport=Nones))
 return dict(q=q,radix=B,N=N,phase=rows)
if __name__=='__main__':
 rows=[path(16,4,300,17),path(64,4,800,23),path(64,8,800,29)]
 for r in rows:print(r,flush=True)
 open('scratch-route-inverse-pressure-credit-transport.json','w').write(json.dumps(rows,indent=2))
