from fractions import Fraction
from math import isqrt
from itertools import permutations
from pathlib import Path
from random import Random
import json

def closure(N,gens):
 good=[False]*N;good[0]=True
 for z in range(1,N):good[z]=any(z>=g and good[z-g] for g in gens)
 return good

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def stocks(N,good):
 M=2*N;dp=[0]*(M+1);witness={}
 for d in range(N-1,0,-1):
  if good[d]:continue
  cand=[]
  for p in range(2,M//d+1):
   if not prime(p):continue
   g=d
   while (g<N and not good[g]) or (g//d)%p==0:g+=d
   cand.append(((p*p-1)*(g*g-d*d)+dp[d*p],p,g,d*p))
  win=min(cand);dp[d]=win[0];witness[d]=win[1:]
 bestgreen=None
 for q in range(1,2*N+1):
  if q<N and not good[q]:continue
  A=[]
  for residue in range(q):
   a=residue
   if residue:
    while a<N and not good[a]:a+=q
   A.append(a)
  V=Fraction(sum(A[r]*A[-r%q] for r in range(q)),2*q)-Fraction(q*q-1,12)
  if bestgreen is None or (V,q)<bestgreen[:2]:bestgreen=(V,q,A)
  if q>=2*N:
   holes=[r for r in range(1,N) if not good[r]]
   assert V==q*len(holes)-sum(holes)
 chain=[];d=1
 while d<N and not good[d]:
  p,g,to=witness[d];assert (g>=N or good[g]) and g%d==0 and(g//d)%p
  chain.append((d,p,g));d=to
 mixed=Fraction(dp[1],12)
 return min(mixed,Fraction(N-1,N)*bestgreen[0]),mixed,bestgreen,chain

def ceilroot(x):
 z=isqrt(x.numerator//x.denominator)
 return z if z*z==x else z+1

def compileword(N):
 gens=[];good=closure(N,gens);VM=Fraction(N*N-1,3);raw,*_=stocks(N,good);ledger=[]
 while not good[1]:
  cand=[];R=ceilroot(VM)
  for g in range(1,N):
   if good[g]:continue
   nxt=closure(N,gens+[g]);newraw,*_=stocks(N,nxt)
   U=sum(not good[z] for z in range(g,N,g))
   hold2=2*g>=N or good[2*g]
   cost=min(Fraction(4*R,g)+2,Fraction(U if hold2 else 2*U)+2)
   score=(raw-newraw)/cost
   cand.append((score,g,-newraw,nxt))
  _,g,negative,good=max(cand,key=lambda t:t[:3]);ledger.append((g,VM));gens.append(g);raw=-negative;VM=min(VM,raw)
 return ledger

stats={'histories':0,'passes':0,'moves':0,'comparisons':0,'scans':0,'stock_checks':0,'payer_checks':0,'mixed_basis_checks':0,'initial_convex_moment_checks':0,'hole_payer_checks':0}
cache={}
for N in (2,4,8,16,32):
 word=compileword(N);gens=[];valid=[]
 for g,V in word:
  good=closure(N,gens);raw,mixed,green,chain=stocks(N,good)
  U=sum(not good[z] for z in range(g,N,g));hold2=2*g>=N or good[2*g]
  valid.append((g,V,raw,mixed,green,chain,U,hold2));gens.append(g)
 cache[N]=valid

def execute(p,N):
 a=list(p);n=len(a)
 initialD=[i-x for i,x in enumerate(a)]
 rhs=sum(2**(2*i) for i in range(n))
 for sign in (-1,1):
  assert sum(2**(sign*d+n-1) for d in initialD)<=rhs
  stats['initial_convex_moment_checks']+=1
 for g,V,raw,mixed,green,chain,U,hold2 in cache[N]:
  Q=sum((i-x)**2 for i,x in enumerate(a))
  assert Fraction(Q,n)<=V
  if chain:
   H=chain[-1][0]*chain[-1][1]
   assert all(a[i]<a[i+H] for i in range(max(0,n-H)))
   for d,b,gg in chain:
    assert all(a[i]<a[i+gg] for i in range(max(0,n-gg)));stats['mixed_basis_checks']+=1
   assert Fraction(Q,n)<=mixed
  GV,q,A=green
  assert all(a[i]<a[i+q] for i in range(max(0,n-q)))
  for aa in A:
   if aa:assert all(a[i]<a[i+aa] for i in range(max(0,n-aa)))
  assert Fraction(Q,n)<=Fraction(N-1,N)*GV
  stats['stock_checks']+=1
  w=c=0
  if g<n:
   for i in range(g,n):
    j=i
    while j>=g:
     c+=1
     if a[j-g]<a[j]:break
     a[j-g],a[j]=a[j],a[j-g];j-=g;w+=1
  assert w*w*g*g<=4*n*n*V
  assert 2*w<=n*U if hold2 else w<=n*U
  stats['hole_payer_checks']+=1
  assert c<=w+max(n-g,0)
  stats['payer_checks']+=1;stats['passes']+=1;stats['moves']+=w;stats['comparisons']+=c;stats['scans']+=max(n-g,0)
 assert a==list(range(n));stats['histories']+=1
for n in range(2,9):
 N=2**((n-1).bit_length())
 for p in permutations(range(n)):execute(p,N)
r=Random(272015)
for n in (9,12,15,16,17,24,31,32):
 N=2**((n-1).bit_length())
 for rep in range(30):
  p=list(range(n));r.shuffle(p);execute(p,N)
result=dict(stats=stats,words={N:[g for g,*_ in ledger] for N,ledger in cache.items()})
print(json.dumps(result,indent=2))
Path('scratch-agent-oct27-algebra-global-finite-hole-paid-stock-audit.json').write_text(json.dumps(result,indent=2)+'\n')

