from math import sqrt,log2,gcd
from pathlib import Path
import json

def setup(N):
 M=2*N
 sieve=[True]*(M+1);sieve[0]=sieve[1]=False
 for p in range(2,int(M**.5)+1):
  if sieve[p]:
   for z in range(p*p,M+1,p):sieve[z]=False
 primes=[p for p in range(2,M+1) if sieve[p]]
 edge=[]
 for d in range(1,N):
  row=[]
  for p in primes:
   if d*p>M:break
   allowed=sum(1<<g for g in range(d,N,d) if (g//d)%p)
   u=(N+d-1)//d
   if u%p==0:u+=1
   row.append((p,d*p,allowed,d*u))
  edge.append(row)
 def stock(S,needpath=False):
  dp=[0.]*(M+1);nexts={}
  for d in range(N-1,0,-1):
   if S>>d&1:continue
   best=None
   for p,to,allowed,vac in edge[d-1]:
    candidates=S&allowed
    g=(candidates&-candidates).bit_length()-1 if candidates else vac
    vv=(p*p-1)*(g*g-d*d)+dp[to]
    cand=(vv,p,to,g)
    if best is None or cand<best:best=cand
   dp[d]=best[0];nexts[d]=best[1:]
  if needpath:
   chain=[];d=1
   while d<N and not(S>>d&1):
    p,to,g=nexts[d];chain.append((d,p,g));d=to
   return dp[1]/12,chain,d
  return dp[1]/12
 def add(S,g):
  x=S;j=g;mask=(1<<N)-1
  while j<N:x=(x|(x<<j))&mask;j*=2
  return x
 return stock,add

def greenstock(N,S):
 pos=S&~1
 q=(pos&-pos).bit_length()-1 if pos else N
 A=[]
 for residue in range(q):
  g=residue
  if residue:
   while g<N and not(S>>g&1):g+=q
  A.append(g)
 return sum(A[r]*A[-r%q] for r in range(q))/(2*q)-(q*q-1)/12,q

def search(N):
 stock,add=setup(N)
 gmasks=[0]+[sum(1<<z for z in range(g,N,g)) for g in range(1,N)]
 S=1;Vraw=min(stock(S),greenstock(N,S)[0]);VM=(N*N-1)/3;fee=0;rows=[]
 while not(S>>1&1) and len(rows)<3*(N.bit_length())**2:
  best=None
  for g in range(1,N):
   if S>>g&1:continue
   ss=add(S,g);vv=min(stock(ss),greenstock(N,ss)[0])
   U=(N-1)//g-(S&gmasks[g]).bit_count()
   hold2=2*g>=N or bool(S>>(2*g)&1)
   cc=min(4*sqrt(VM)/g+2,(U if hold2 else 2*U)+2)
   score=(Vraw-vv)/cc
   cand=(score,g,-vv,ss,cc)
   if best is None or cand[:3]>best[:3]:best=cand
  _,g,nv,S,cc=best;Vraw=-nv;VM=min(VM,Vraw);fee+=cc
  _,ch,H=stock(S,True)
  rows.append(dict(g=g,fee=cc,Vraw=Vraw,VM=VM,chain=ch,H=H))
 return dict(N=N,passes=len(rows),fee=fee,norm=fee/log2(N)**2,rows=rows)
rows=[]
for N in (16,32,64,128,256,512,1024):
 rr=search(N);rows.append(rr);print(N,rr['passes'],round(rr['fee'],4),round(rr['norm'],4),[x['g'] for x in rr['rows']],flush=True)
Path('scratch-agent-oct27-algebra-global-hole-green-mixed-paid-probe.json').write_text(json.dumps(rows,indent=2)+'\n')
