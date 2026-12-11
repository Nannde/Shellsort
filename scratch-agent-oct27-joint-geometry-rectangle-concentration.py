"""Fresh actual SS5 row threshold concentration with no independent cut input."""
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
from random import Random
from scratch_root_oct27_blocker_triple_payment import run_pass
from scratch_root_oct27_gray_residue_record_compiler import helpers

def moment(values):
 n=len(values);mean=sum(values,Fraction())/n
 return sum((x-mean)**2 for x in values)/n

def circle(values,bounds):
 h=(len(values)-1).bit_length();assert len(values)==1<<h
 for v,Q in enumerate(bounds):
  assert all(values[(u+(1<<v))%len(values)]-values[u]<=Q for u in range(len(values)))
 assert moment(values)<=sum((Q*Q/4 for Q in bounds),Fraction())
 if h:
  m=len(values)//2;av=[(values[u]+values[u+m])/2 for u in range(m)]
  assert moment(values)==moment(av)+sum((values[u]-values[u+m])**2 for u in range(m))/(4*m)
  circle(av,bounds[:-1])

def analyze(source,H):
 n=len(source);h=H.bit_length()-1;C=H
 while C<n:C*=2
 B=C//H;a=list(source);stats=Counter();serial=0
 def execute(g):
  nonlocal serial
  ev,cc=run_pass(a,g,serial);serial+=len(ev)
  stats['moves']+=len(ev);stats['comparisons']+=cc;stats['scans']+=max(0,n-g)
  return ev
 # Real H-acquisition has not got matching premise and must be literal.
 for i in range(H,n):
  j=i
  while j>=H:
   stats['comparisons']+=1
   if a[j-H]<a[j]:break
   a[j-H],a[j]=a[j],a[j-H];stats['moves']+=1;j-=H
 stats['scans']+=max(0,n-H)
 e=3*H//2;power=e;es=[]
 while power<C:es.append(power);power*=3
 for g in es[::-1]:execute(g)
 q=B//2
 while q:
  rowW=rowspan=rowbinary=0
  for v in range(h-2,-1,-1):
   ev=execute(q*H+3*(1<<v));rowW+=len(ev);rowspan+=sum(e['delta'] for e in ev)
  bounds=[Fraction(q)+Fraction(3*(1<<v),H) for v in range(h-1)]+[Fraction(3,2)]
  positions=[0]*n
  for i,key in enumerate(a):positions[key]=i
  boundary_occupation=Counter()
  t=[0]*H;sumzero=0
  for cut in range(n-1):
   if cut==0:
    boundary_occupation.update(range(H))
   t[positions[cut]%H]+=1;sumzero+=positions[cut]
   boundary_occupation.update(u+H*t[u]-(cut+1) for u in range(H))
   f=[Fraction(t[u])+Fraction(u,H) for u in range(H)]
   z=[f[(3*u)%H] for u in range(H)]
   circle(z,bounds)
   M=sumzero-cut*(cut+1)//2
   assert M==H*H*moment(f)/2-Fraction(H*H-1,24)
   assert M<=H*H*sum((Q*Q for Q in bounds),Fraction())/8
   stats['actual_cut_stock_checks']+=1
  key_convolution=Counter(positions[key]-key+j for key in range(n) for j in range(H))
  assert boundary_occupation==key_convolution
  stats['ordinary_occupation_convolutions']+=1
  retained=[q*H+3*(1<<v) for v in range(h-1)]+[3*H//2]
  excess=sum((g*g-4**v for v,g in enumerate(retained)),0)
  assert 4*sum((positions[key]-key)**2 for key in range(n))<=n*excess
  for w in (Fraction(2),Fraction(1,2)):
   left=sum((w**(2*(positions[key]-key)) for key in range(n)),Fraction())/n
   right=Fraction(1)
   for v,g in enumerate(retained):
    left*=w**(1<<v)+w**(-(1<<v))
    right*=w**g+w**(-g)
   assert left<=right
   stats['exact_cosh_ratio_checks']+=1
  stats['actual_rows']+=1;q//=2
 return dict(n=n,H=H,**stats)
def main():
 rng=Random(2710733);rows=[]
 for n in (17,33,64,65,128,129,256):
  for H in (4,8,16,32):
   if H<n:
    for _ in range(2):
     x=list(range(n));rng.shuffle(x);rows.append(analyze(x,H))
 # Same source stressing every q-row, not independent worst entries.
 for h in (3,4,5):
  H=1<<h;B=1<<h;n=H*B
  def rev(x):return int(f'{x:0{h}b}'[::-1],2)
  x=[B*(H-1-rev(i%H))+i//H for i in range(n)]
  rows.append(analyze(x,H))
 counts=Counter()
 for row in rows:counts.update({k:v for k,v in row.items() if k not in ('n','H')})
 Path('scratch-agent-oct27-joint-geometry-rectangle-concentration-audit.json').write_text(json.dumps(dict(histories=len(rows),counts=dict(counts),rows=rows),indent=2),encoding='utf-8')
 print(json.dumps(dict(histories=len(rows),**counts)))
if __name__=='__main__':main()
