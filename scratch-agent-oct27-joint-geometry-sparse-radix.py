"""New input-independent sparse-radix quotient word; all premises checked literally."""
import json,math
from collections import Counter,defaultdict
from pathlib import Path
from random import Random
from fractions import Fraction
from scratch_root_oct27_gray_residue_record_compiler import bands,gray_rank,helpers
from scratch_root_oct27_blocker_triple_payment import run_pass

def requests(n,b,s):
 for H,C,bi in bands(n,b):
  gs={H*(1<<k) for k in range(bi)};gs.update(3*H*(1<<k) for k in range(bi-1))
  for r in range(1,H):
   qs=[1] if r.bit_count()%2 else [1<<k for k in range(bi) if r==3*(r&-r) or k%s==0]
   gs.update(q*H+r for q in qs if q*H+r<n)
  for g in sorted(gs,key=lambda g:gray_rank(g,C)):
   if g<n:
    for h in helpers(g,C):
     if h<n:yield H,C,g,h

def arithmetic(n,b,s):
 desc=list(requests(n,b,s));S={0};checks=0
 for t,(H,C,o,g) in enumerate(desc):
  for p in (2*g,3*g):assert p>=n or p in S;checks+=1
  if g==o and g%H and g!=3*(g&-g):
   for H2,C2,o2,h in desc[t+1:]:
    if H2!=H or h&-h!=g&-g:break
    assert g+h>=n or g+h in S
    assert 2*g+h>=n or 2*g+h in S
    checks+=2
  S.add(g)
  for k in range(g,n):
   if k-g in S:S.add(k)
 assert 1 in S
 return checks

def analyze(source,b,s):
 n=len(source);a=list(source);serial=0;last=None;stats=Counter();pools=set();phys=set();bybank=defaultdict(lambda:dict(W=0,terminal=0,charge=Fraction(),radixdonor=Fraction(),specialdonor=Fraction(),low=0));bandrows={}
 for H,C,o,g in requests(n,b,s):
  assert all(a[i]<a[i+p] for p in (2*g,3*g) for i in range(max(0,n-p)))
  ev,cc=run_pass(a,g,serial);serial+=len(ev);q,r=divmod(g,H);v=g&-g
  stats['moves']+=len(ev);stats['comparisons']+=cc;stats['scans']+=n-g;stats['passes']+=1
  row=bandrows.setdefault(H,dict(H=H,B=C//H,Wnz=0))
  ordinary=o==g and r and g!=3*v
  if ordinary:row['Wnz']+=len(ev)
  even=ordinary and not r.bit_count()%2
  special=even and r==3*(r&-r);A=2 if special else 1<<s
  dat=bybank[H,v]
  if even:
   dat['W']+=len(ev)
   if q==1:dat['terminal']+=len(ev)
  shared={}
  if even and last and (H,r,A*q)==last[:3]:
   oldg,old,oldshared,oldold=last[3:];shift=oldg-g
   for e in old.values():
    p=old.get(e['i']-shift)
    if p and p['A']<e['b']:shared[e['i']]=(p,e)
   targets=[]
   for right in old.values():
    left=old.get(right['i']-shift)
    if left and left['A']>right['b']:targets.append((left,right,(A-1)*q,6,'BT'))
   for i,(pl,pr) in shared.items():
    if pl['i'] not in oldshared or pr['i'] not in oldshared:continue
    left,right=oldold[i-A*(A-1)*q*H],oldold[i-(A-1)*q*H]
    targets.append((left,right,(A-1)**2*q,1,'SA'))
   D=2*v;aa=H//D
   for left,right,m,fee,kind in targets:
    dat['charge']+=fee
    if m<4:dat['low']+=fee;continue
    src=old if kind=='BT' else oldold
    witness={src[left['i']+k*H]['id']:src[left['i']+k*H] for k in range(m)}
    for t in range(left['i']+H,right['i']-H+1,D):witness[src[t]['id']]=src[t]
    assert len(witness)==(m-2)*aa+2
    for p in witness.values():
     assert (p['j'],p['A']) in right['middle']
     token=right['id'],p['A'];pair=H,v,right['i'],p['j']
     assert token not in pools and pair not in phys;pools.add(token);phys.add(pair)
     if special:
      assert Fraction(fee,len(witness))<=Fraction(24*D,p['j']-right['i'])
      dat['specialdonor']+=Fraction(D,p['j']-right['i'])
     else:
      # Uniform-window charging retains the gain log_A B.
      coeff=Fraction(2*fee*D,m*H)
      assert Fraction(fee,len(witness))<=coeff
      dat['radixdonor']+=coeff
  oldold=last[4] if even and last and (H,r,A*q)==last[:3] else {}
  last=(H,r,q,g,{e['i']:e for e in ev},shared,oldold) if even and q>=A else None
 for (H,v),dat in bybank.items():
  assert dat['W']<=6*dat['terminal']+dat['charge']
  assert dat['charge']<=dat['radixdonor']+24*dat['specialdonor']+dat['low']
  B=bandrows[H]['B'];J=math.ceil(math.log2(B)/s)
  # BT range qH .. AqH: 2feeD/mH * N*(A-1)qH/D <=12N.
  # SA range (2A-1)qH .. A²qH: analogous bound <=2N.
  assert dat['radixdonor']<=14*n*J
  # This narrower special-residue ceiling is an OBSERVED diagnostic only.
  # Expanded donor gaps do not stay congruent to r modulo H. The all-size
  # proved ceiling is the full valuation pool O(N log B), below.
  assert dat['specialdonor']<=n*(math.log(B)+1)+1e-8
  stats['observed_special_scaled_ceiling']+=dat['specialdonor']<=Fraction(2*v,H)*n*(math.log(B)+1)+1e-8
  assert dat['low']<=7*n # special at q1/q2 only
  stats['bank_inequalities']+=1
 assert a==list(range(n))
 stats['dense_tokens']=len(pools)
 return dict(n=n,b=b,s=s,**stats,bands=list(bandrows.values()))
def main():
 rng=Random(2710731);rows=[];arith=0
 for n in (16,32,64,128,256,512,1024):
  for b in (2,3,4,5,6,8):
   for s in (2,3,4):arith+=arithmetic(n,b,s)
 for n in (33,64,65,128,129,256,512):
  for b in (3,4,5,6):
   for s in (2,3,4):
    for _ in range(2):
     x=list(range(n));rng.shuffle(x);rows.append(analyze(x,b,s))
 for L in range(7,11):
  n=1<<L;K=4*((n+5)//6);raw=[2*i+2*K if i%2==0 else 2*i+1 for i in range(n)];r={x:k for k,x in enumerate(sorted(raw))}
  for s in (2,3,4):rows.append(analyze([r[x] for x in raw],L-2,s))
 counts=Counter()
 for row in rows:counts.update({k:v for k,v in row.items() if k not in ('n','b','s','bands')})
 out=dict(arithmetic_checks=arith,histories=len(rows),counts=dict(counts),rows=rows)
 Path('scratch-agent-oct27-joint-geometry-sparse-radix-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
 print(json.dumps(dict(arithmetic_checks=arith,histories=len(rows),**counts)))
if __name__=='__main__':main()
