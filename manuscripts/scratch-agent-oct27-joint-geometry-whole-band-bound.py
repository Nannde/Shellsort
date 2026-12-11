"""Fresh all-input band interface audit from dense shared donor witnesses."""
import json,math
from collections import Counter,defaultdict
from pathlib import Path
from random import Random
from fractions import Fraction
from scratch_root_oct27_mixed_span_successors import requests
from scratch_root_oct27_blocker_triple_payment import run_pass

def beta(a,m):return 1 if m==1 else (m-2)*a+2

def analyze(source,bits):
 a=list(source);n=len(a);serial=0;last=None;stats=Counter();bands={};donors=set();physical=set();bankdata=defaultdict(lambda:dict(highW=0,terminal=0,charge=Fraction(),donor=Fraction()))
 for H,C,o,g in requests(n,bits):
  ev,cc=run_pass(a,g,serial);serial+=len(ev);q,r=divmod(g,H);v=g&-g
  row=bands.setdefault(H,dict(H=H,B=C//H,W=0,C=0,scans=0,nonzero_nonexception=0))
  row['W']+=len(ev);row['C']+=cc;row['scans']+=n-g
  stats['moves']+=len(ev);stats['comparisons']+=cc;stats['scans']+=n-g
  eligible=g==o and r and not r.bit_count()%2
  if g==o and r and g!=3*v:row['nonzero_nonexception']+=len(ev)
  if eligible and q>=4:
   data=bankdata[H,v];data['highW']+=len(ev)
   if q==4:data['terminal']+=len(ev)
  shared={}
  if eligible and last and (H,r,2*q)==last[:3]:
   oldg,old,oldshared,oldold=last[3:];by={e['i']:e for e in ev};s=oldg-g
   blocked=[]
   for e in old.values():
    p=old.get(e['i']-s)
    if p:
     if p['A']<e['b']:shared[e['i']]=(p,e)
     else:blocked.append((p,e))
   if q>=4:
    data=bankdata[H,v];D=2*v;aa=H//D
    for left,right in blocked:
     m=q;pool={old[left['i']+k*H]['id']:old[left['i']+k*H] for k in range(m)}
     for t in range(left['i']+H,right['i']-H+1,D):pool[old[t]['id']]=old[t]
     assert len(pool)==beta(aa,m)
     data['charge']+=6
     for p in pool.values():
      assert (p['j'],p['A']) in right['middle']
      token=(right['id'],p['A']);pair=(H,v,right['i'],p['j'])
      assert token not in donors and pair not in physical;donors.add(token);physical.add(pair)
      assert Fraction(6,len(pool))<=Fraction(24*D,p['j']-right['i'])
      data['donor']+=Fraction(D,p['j']-right['i'])
    for i,(pl,pr) in shared.items():
     if pl['i'] not in oldshared or pr['i'] not in oldshared:continue
     oldby=oldold;m=q;left,right=oldby[i-2*m*H],oldby[i-m*H]
     pool={oldby[left['i']+k*H]['id']:oldby[left['i']+k*H] for k in range(m)}
     for t in range(left['i']+H,right['i']-H+1,D):pool[oldby[t]['id']]=oldby[t]
     assert len(pool)==beta(aa,m)
     data['charge']+=1
     for p in pool.values():
      assert (p['j'],p['A']) in right['middle']
      token=(right['id'],p['A']);pair=(H,v,right['i'],p['j'])
      assert token not in donors and pair not in physical;donors.add(token);physical.add(pair)
      assert Fraction(1,len(pool))<=Fraction(8*D,p['j']-right['i'])
      data['donor']+=Fraction(D,p['j']-right['i'])
  oldold=last[4] if eligible and last and (H,r,2*q)==last[:3] else {}
  last=(H,r,q,g,{e['i']:e for e in ev},shared,oldold) if eligible and q>=2 else None
 for (H,v),d in bankdata.items():
  assert d['highW']<=6*d['terminal']+d['charge']
  assert d['charge']<=24*d['donor']
  B=bands[H]['B'];D=2*v
  stock=sum((Fraction(D,h) for h in range(H,min(B*H,n)) if h&-h==v),Fraction())*n
  assert d['donor']<=stock
  assert float(stock)<=n*(math.log(B)+Fraction(1,2))+1e-8
  stats['high_valuation_checks']+=1
 for H,row in bands.items():
  B=row['B'];L=max(H.bit_length()-2,0)
  bound=Fraction(9,4)*n*H+24*n*L*(math.log(B)+.5)
  assert row['nonzero_nonexception']<=bound
  row['analytic_bound']=float(bound)
  stats['whole_band_bound_checks']+=1
 assert a==list(range(n))
 return dict(n=n,bits=bits,**stats,bands=list(bands.values()),selected_high_dense_tokens=len(donors))
def main():
 rng=Random(2710730);rows=[]
 for line in Path('scratch-root-oct27-gray-wholeword-witnesses.jsonl').read_text(encoding='utf-8-sig').splitlines():
  x=json.loads(line);rows.append(analyze(x['input'],x['B'].bit_length()-1))
 for n in (17,33,64,65,128,129,256,512):
  for b in (2,3,4,5,6):
   for _ in range(3):
    x=list(range(n));rng.shuffle(x);rows.append(analyze(x,b))
 for L in range(7,12):
  n=1<<L;K=4*((n+5)//6);raw=[2*i+2*K if i%2==0 else 2*i+1 for i in range(n)];rank={x:k for k,x in enumerate(sorted(raw))}
  rows.append(analyze([rank[x] for x in raw],L-2))
 counts=Counter()
 for row in rows:counts.update({k:v for k,v in row.items() if k not in ('n','bits','bands')})
 Path('scratch-agent-oct27-joint-geometry-whole-band-bound-audit.json').write_text(json.dumps(dict(histories=len(rows),counts=dict(counts),rows=rows),indent=2),encoding='utf-8')
 print(json.dumps(dict(histories=len(rows),**counts)))
if __name__=='__main__':main()
