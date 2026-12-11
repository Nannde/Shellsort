"""Exact weighted inverse-network recursion at n16 for selected actual outputs.
No independent intermediate-output maxima are multiplied.
"""
from functools import lru_cache
import importlib.util,json,time

def gray(n):
 if n==1:return[0]
 a=gray(n//2);return[2*x for x in a]+[2*x+1 for x in a[::-1]]
def network(n):
 m=n//2
 return[(i,m+j)for d in gray(n)for i in range(m)if 0<=(j:=i+d-(m-1))<m]
def replay(p,E):
 p=list(p);W=0
 for i,j in E:
  if p[i]>p[j]:p[i],p[j]=p[j],p[i];W+=1
 return tuple(p),W

def partition(y,E,cap=3000000):
 # Literal coherent numeric inverse at EVERY comparator. Positions at a
 # checkpoint must satisfy every previously processed left-right edge,
 # because left values only decrease and right values only increase.
 old=[set()]
 for i,j in E:old.append(old[-1]|{(i,j)})
 visits=0
 @lru_cache(None)
 def inv(t,y):
  nonlocal visits
  visits+=1
  if visits>cap:raise RuntimeError('UNKNOWN state budget')
  if t==0:return 1
  i,j=E[t-1]
  if y[i]>y[j]:return 0
  ans=inv(t-1,y)
  x=list(y);x[i],x[j]=x[j],x[i];x=tuple(x)
  if all(x[a]<x[b]for a,b in old[t-1]):ans+=2*inv(t-1,x)
  return ans
 start=time.monotonic()
 try:return dict(status='exact',partition=inv(len(E),tuple(y)),states=visits,seconds=time.monotonic()-start)
 except RuntimeError as e:return dict(status=str(e),states=visits,seconds=time.monotonic()-start)
if __name__=='__main__':
 rows=[]
 for n in [4,8,16]:
  E=network(n);sources=[]
  if n<=8:sources=[tuple(range(n))]
  else:
   for line in open('scratch-route-inverse-pressure-biclique-climb.txt'):
    if line.startswith('n=16 '):sources.append(tuple(json.loads(line.split('source=')[1])))
  for p in sources:
   y,w=replay(p,E);out=partition(y,E);row=dict(n=n,source=p,output=y,actual_source_moves=w,**out);print(row,flush=True);rows.append(row)
 open('scratch-route-inverse-pressure-coherent-network-partition.json','w').write(json.dumps(rows,indent=2))
