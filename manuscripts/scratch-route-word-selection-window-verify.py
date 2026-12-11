from pathlib import Path
import importlib.util,itertools,random,json,time
from fractions import Fraction as F

def load(name,file):
 s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(file));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
win=load("win","scratch-route-word-selection-window.py")
lit=load("lit","scratch-route-word-selection-divisibility.py")
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import certify_cycle_price
rng=random.Random(20261017);out={"real_windows":0,"marker_fees":0,"cycle_windows":0,"joint_witnesses":0,"record_passes":0};start=time.time()

def marked_run(x,word):
 a=list(x);fees=[0]*len(x);R=0
 for g in word:
  for i in range(g,len(a)):
   j=i
   while j>=g:
    if a[j-g]<a[j]:break
    fees[a[j]]+=1;a[j-g],a[j]=a[j],a[j-g];j-=g
   if j<g:R+=1
 return sum(fees),fees,R
for q in range(2,8):
 c=q*(q-1)
 words=[(1,),tuple(range(min(c-1,7),0,-1)),(2,1),(3,2,1)]
 for w in words:
  G=graph_at_modulus((q,q+1),w,max_states=5000,max_work=100000000)
  assert G["status"]=="exact";adj=[[] for _ in G["states"]]
  for ei,e in enumerate(G["edges"]):adj[e[0]].append(ei)
  for trial in range(30):
   u=rng.randrange(len(adj));path=[]
   for j in range(rng.randrange(1,80)):
    ei=rng.choice(adj[u]);path.append(ei);u=G["edges"][ei][1]
   z=win.embed_window(G,path);x=z["input"];W,fees,R=marked_run(x,w)
   assert W==lit.run(x,w)[1].W
   for rank,ei in enumerate(path,z["prefix"]):
    assert fees[rank]==G["edges"][ei][3];out["marker_fees"]+=1
   assert W>=z["window_fee"];out["real_windows"]+=1
   # All actual intermediate entries retain S, so each pass's record cap applies.
   a=x
   for g in w:
    Wg,fg,Rg=marked_run(a,(g,));assert Rg<=c
    a=lit.run(a,(g,))[0];out["record_passes"]+=1
  if q<=5:
   cert=certify_cycle_price(G,max_cycle_work=20000000,max_cells=1000000)
   assert cert["status"]=="exact";rho=F(cert["mean"]);cyc=cert["cycleEdges"]
   for ell in (1,2,5,17,40,100):
    paths=[[cyc[(k+j)%len(cyc)] for j in range(ell)] for k in range(len(cyc))]
    path=max(paths,key=lambda P:sum(G["edges"][ei][3] for ei in P))
    assert sum(G["edges"][ei][3] for ei in path)>=ell*rho
    z=win.embed_window(G,path);n=ell+2*q*G["heightBound"]
    x=z["input"]+tuple(range(len(z["input"]),n));cost=lit.run(x,w)[1]
    for A,B,C in ((1,0,0),(0,1,0),(0,0,1),(1,1,1),(2,3,5)):
     pi=(A+B)*rho+(B+C)*len(w)
     assert A*cost.W+B*cost.C+C*cost.B>=ell*pi
     out["joint_witnesses"]+=1
    out["cycle_windows"]+=1
for exponent in (10,20,50,100,200,500):
 n=10**exponent;z=win.source_parameters(n)
 assert z["q"]>=2 and z["denominator"]>0
out["status"]="PASS";out["seconds"]=time.time()-start
Path(__file__).with_name("scratch-route-word-selection-window-audit.json").write_text(json.dumps(out,indent=2));print(json.dumps(out))
