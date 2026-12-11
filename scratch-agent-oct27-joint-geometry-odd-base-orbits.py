"""Arbitrary odd-base actual affine orbit; no old validator is called."""
from math import gcd
from random import Random
from collections import Counter
from pathlib import Path
import json

def raw_from_coeff(k,C,w):
 q=1<<k;v=[None]*q
 for m in range(q):
  pos=C+sum(w[j] for j in range(k) if m>>j&1)
  r=pos%q;assert v[r] is None;v[r]=m-q*(pos//q)
 return v

def infinite_pass(v,g):
 q=len(v);L=q//gcd(q,g);out=[None]*q;W=0
 for i,key in enumerate(v):
  left=right=0
  for t in range(1,L+1):
   p=i-t*g;z=v[p%q]+q*(p//q)-key
   if z>0:left+=(z+L*g-1)//(L*g)
   p=i+t*g;z=key-v[p%q]-q*(p//q)
   if z>0:right+=(z+L*g-1)//(L*g)
  W+=left;dest=i+g*(right-left);r=dest%q
  assert out[r] is None;out[r]=key-q*(dest//q)
 return out,W

def active(k,a):return {2**j*a**b for j in range(k+1) for b in range(k-j+1)}
def ready(k,a,rng,descending=False):
 left=active(k,a);w=[]
 while left:
  ava=[g for g in left if 2*g not in left and a*g not in left]
  g=max(ava) if descending else rng.choice(ava);left.remove(g);w.append(g)
 return w

def periodic(k,a,word):
 q=1<<k;weights=[2**j*a**(k-j) for j in range(k)];C=sum(weights);ws=[-x for x in weights];v=raw_from_coeff(k,C,ws);stats=Counter()
 for g in word:
  for parent in (2*g,a*g):assert all(v[r]<v[(r+parent)%q]+q*((r+parent)//q) for r in range(q))
  got,W=infinite_pass(v,g)
  j=(g&-g).bit_length()-1
  if j==k:expected=0
  elif ws[j]==-g:C-=g;ws[j]=g;expected=q//2;stats['initial_digit_passes']+=1
  else:
   assert ws[j]==a*g
   c=(a-1)//2;C+=c*g;ws[j]=g;expected=c*q//2;stats['recurrent_digit_passes']+=1
  assert W==expected and got==raw_from_coeff(k,C,ws)
  v=got;stats['period_moves']+=W;stats['period_passes']+=1
 assert ws==[1<<j for j in range(k)]
 assert stats['period_moves']==q*(k*4+(a-1)*k*(k+1))//8
 assert all(v[r]==r-C for r in range(q))
 return dict(k=k,a=a,q=q,**stats)

def finite(n,k,a,rng):
 q=1<<k;weights=[2**j*a**(k-j) for j in range(k)];D=sum(weights)+q;p=k*(k+3)//2
 assert n>=64*D*(p+1)
 coeff=[-x for x in weights];C=sum(weights);base=raw_from_coeff(k,C,coeff)
 raw=[base[i%q]+q*(i//q) for i in range(n)]
 rank={v:i for i,v in enumerate(sorted(raw))};x=[rank[v] for v in raw];arr=x[:]
 # Full {2,a}-smooth parent-ready word below actual N, with all high orders.
 left=set();z=1
 while z<n:
  t=z
  while t<n:left.add(t);t*=2
  z*=a
 word=[]
 while left:
  ava=[g for g in left if 2*g not in left and a*g not in left]
  g=rng.choice(ava);left.remove(g);word.append(g)
 stats=Counter();time=0
 for g in word:
  for parent in (2*g,a*g):assert all(arr[i]<arr[i+parent] for i in range(max(0,n-parent)))
  pre=arr[:];w=cc=0
  for root in range(g,n):
   j=root
   while j>=g:
    cc+=1
    if arr[j-g]<arr[j]:break
    arr[j-g],arr[j]=arr[j],arr[j-g];raw[j-g],raw[j]=raw[j],raw[j-g];w+=1;j-=g
  stats['moves']+=w;stats['comparisons']+=cc;stats['scans']+=n-g;stats['passes']+=1
  if g not in active(k,a):assert w==0
  else:
   j=(g&-g).bit_length()-1
   if j<k:
    factor=1 if coeff[j]==-g else (a-1)//2
    assert w>=factor*n//4
    if coeff[j]==-g:C-=g;coeff[j]=g
    else:C+=factor*g;coeff[j]=g
    time+=1
   predicted=raw_from_coeff(k,C,coeff);margin=4*D*time
   for i in range(margin,n-margin):assert raw[i]==predicted[i%q]+q*(i//q)
   stats['actual_interior_equalities']+=max(0,n-2*margin)
 assert arr==list(range(n))
 lower=n*(4*k+(a-1)*k*(k+1))//16
 assert stats['moves']>=lower
 return dict(n=n,k=k,a=a,proved_lower=lower,**stats)

def main():
 rng=Random(2710736);rows=[];finite_rows=[];tot=Counter()
 for a in (3,5,7,9,11,15,21):
  for k in range(1,7):
   for rep in range(4):rows.append(periodic(k,a,ready(k,a,rng,rep==0)))
 n=65536
 for a in (3,5,7,9,11):
  k=1
  while True:
   kk=k+1;q=1<<kk;D=sum(2**j*a**(kk-j) for j in range(kk))+q;p=kk*(kk+3)//2
   if 64*D*(p+1)>n:break
   k=kk
  finite_rows.append(finite(n,k,a,rng))
 for n,k,a in ((10001,2,3),(20003,2,5),(60001,2,11)):
  finite_rows.append(finite(n,k,a,rng))
 for row in rows:tot.update({k:v for k,v in row.items() if k not in ('k','a','q')})
 Path('scratch-agent-oct27-joint-geometry-odd-base-orbits-audit.json').write_text(json.dumps(dict(periodic_histories=len(rows),periodic_totals=dict(tot),finite=finite_rows),indent=2),encoding='utf-8')
 print(json.dumps(dict(periodic_histories=len(rows),periodic_totals=dict(tot),finite=finite_rows)))
if __name__=='__main__':main()
