"""Exact difference-constraint cells for whole smooth-prefix marker paths.
Fix strict background masks from one true source, force a new true marked
left event, and replay every accepted integer source. This is source search,
not a global upper certificate and not a relaxation treated as execution.
"""
from pathlib import Path
import importlib.util
import numpy as np
from collections import deque
from random import Random
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('scratch-route-transport-fee-continuation-degree-directed.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def expression(pi,c,g,r):
 q=len(pi);t,s=divmod(g,q);k=(r-s)%q
 return int(pi[r]),int(pi[k]),int(c[r]-c[k]-t-int(r<s))
def inequality(expr,bound,reverse=False):
 i,j,c=expr
 return (i,j,-bound+c) if reverse else (j,i,bound-c) # edge src->dst means adst<=asrc+w

LABELS={}
SAMPLE_CERTS={}
def label(edge,value):
 LABELS.setdefault(edge,[]).append(value)
def cell(a,ww):
 q=len(a);ids=np.arange(q);pi=ids.copy();c=np.zeros(q,dtype=np.int64);A=a.copy();edges=[];frames=[]
 edges.extend(((r-1)%q,r,2 if r==0 else 1) for r in range(q))
 for r in range(q):label(edges[r],('q+1',r))
 for g in ww:
  t,s=divmod(g,q);e=A-np.roll(A,s)-t-(ids<s);frames.append((pi.copy(),c.copy(),e.copy()))
  for r in range(q):
   edge=inequality(expression(pi,c,g,r),1 if e[r]>0 else 0,e[r]>0);edges.append(edge);label(edge,('base',g,r,bool(e[r]>0)))
  pn=pi.copy();cn=c.copy();u=np.maximum(e,0)
  for r in np.flatnonzero(e>0):
   k=(int(r)-s)%q;lam=t+int(r<s);pn[r]=pi[k];cn[r]=c[k]+lam;pn[k]=pi[r];cn[k]=c[r]-lam
  A=A-u+np.roll(u,-s);pi=pn;c=cn
  assert np.array_equal(A,a[pi]+c)
 return edges,frames

def path(a,r,ww):
 q=len(a);ids=np.arange(q);events=[];fee=0
 for g in ww:
  t,s=divmod(g,q);e=a-np.roll(a,s)-t-(ids<s);L=e[r]>=0;R=e[(r+s)%q]>0;assert not(L and R)
  events.append((int(r),int(L),int(R)));fee+=int(L);r=(r+s*(int(R)-int(L)))%q;u=np.maximum(e,0);a=a-u+np.roll(u,-s)
 return fee,events

CERT_STATS={}
def solve(base,edges,newedge):
 q=len(base);adj=[[] for _ in range(q)]
 for u,v,w in edges+[newedge]:adj[u].append((v,w))
 a=list(map(int,base));u,v,w=newedge
 if a[v]<=a[u]+w:return np.array(a,dtype=np.int64)
 a[v]=a[u]+w;todo=deque([v]);inqueue={v};depth=[0]*q;pred=[None]*q;pred[v]=(u,w)
 while todo:
  u=todo.popleft();inqueue.remove(u)
  for v,w in adj[u]:
   if a[v]>a[u]+w:
    a[v]=a[u]+w;depth[v]=depth[u]+1;pred[v]=(u,w)
    if depth[v]>=q:
     node=v
     for _ in range(q):
      assert pred[node] is not None;node=pred[node][0]
     start=node;cycle=[]
     while True:
      pu,pw=pred[node];cycle.append((pu,node,pw));node=pu
      if node==start:break
      assert len(cycle)<=q
     assert sum(w for _,_,w in cycle)<0
     CERT_STATS[len(cycle)]=CERT_STATS.get(len(cycle),0)+1
     if len(cycle) not in SAMPLE_CERTS:SAMPLE_CERTS[len(cycle)]=dict(cycle=cycle,labels=[LABELS.get(edge,[])[:4] for edge in cycle])
     return None
    if v not in inqueue:todo.append(v);inqueue.add(v)
 assert all(a[v]<=a[u]+w for u,v,w in edges+[newedge])
 return np.array(a,dtype=np.int64)

def optimize(q,trials=12):
 rng=Random(55810+q);ww=m.word(q);best=None;attempts=feasible=0
 for tr in range(trials):
  z=np.zeros(q,dtype=np.int64)
  if tr%3==0:z[q//2:]=2;z[-1]+=1
  elif tr%3==1:z[0]=q+1
  else:
   for _ in range(q+1):z[rng.randrange(q)]+=1
  a=m.counts(z);f=m.trace(a,ww);r=int(np.argmax(np.where(z>0,f,-1)));score=int(f[r])
  for iteration in range(5):
   edges,frames=cell(a,ww);score,pp=path(a,r,ww);past=edges+[((r-1)%q,r,1 if r==0 else 0)]
   candidates=[]
   for j,(rr,L,R) in enumerate(pp):
    pi,c,e=frames[j];g=ww[j];s=g%q
    if not L:
     attempts+=1;newedge=inequality(expression(pi,c,g,rr),0,True);label(newedge,('targetL',g,rr));aa=solve(a,past,newedge)
     if aa is not None:
      feasible+=1;newscore,newpath=path(aa,r,ww)
      # Every accepted source has exactly the fixed REAL background cell.
      zz=1+np.roll(aa,1)-aa;zz[0]+=1;assert min(zz)>=0 and zz[r]>0
      if newscore>score:candidates.append((newscore,aa))
    if L:past.append(inequality(expression(pi,c,g,rr),0,True))
    elif R:past.append(inequality(expression(pi,c,g,(rr+s)%q),1,True))
    else:
     past.append(inequality(expression(pi,c,g,rr),-1));past.append(inequality(expression(pi,c,g,(rr+s)%q),0))
   if not candidates:break
   score,a=max(candidates,key=lambda x:x[0])
  if best is None or score>best['fee']:
   zz=1+np.roll(a,1)-a;zz[0]+=1;best=dict(q=q,fee=score,r=r,trial=tr,chips=zz.tolist())
 print(dict(q=q,fee=best['fee'],r=best['r'],attempts=attempts,feasible_cells=feasible,negativecycle_lengths=dict(sorted(CERT_STATS.items()))),flush=True)
 return best
if __name__=='__main__':
 import sys,json
 rows=[optimize(q,9) for q in (tuple(map(int,sys.argv[1:])) or (64,128,256,512,1024))]
 Path(__file__).with_suffix('.json').write_text(json.dumps(dict(rows=rows,sample_certificates=SAMPLE_CERTS),indent=2),encoding='utf8')
