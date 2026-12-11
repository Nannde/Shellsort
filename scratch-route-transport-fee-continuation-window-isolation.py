"""Exact all-neighbor isolation constraints under the TRUE child semigroup.
Every failed constraint retains a genuine semigroup/physical-site witness.
"""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec

def module(n,f):
 s=spec_from_file_location(n,Path(__file__).with_name(f));m=module_from_spec(s);s.loader.exec_module(m);return m
P=module('P','scratch-route-transport-fee-continuation-window-hard-periodic.py')
A=module('A','scratch-route-entropy-fee-continuation-adapted-hard.py')

def run(d):
 R=d+1;child=P.W.build(d//2,R,'gray');C=child['conductor'];K=max(C,R);gens=[d,R]+[2*g for g in child['word']];w=[r*R for r in range(d)]
 for h in gens[2:]:w=[min(w[r],h+w[(r-h)%d])for r in range(d)]
 full=P.W.build(d,R,'gray');odd=[g for g in full['word']if g%2];n=d//8
 choices=[lo for lo in range(K,K+d-2*n+2,2)if ((lo-1)//2)%n==0 and all(g<w[g%d]for g in range(lo,lo+2*n,2))]
 if not choices:return dict(d=d,status='nochoice')
 lo=choices[0];m=n//2;S=[2*i for i in range(m)];T=[lo+2*(m-1+j)for j in range(m)];SS=set(S);TT=set(T)
 # Binary cut0: selected p have p-d LOW, p HIGH. Outsidesource must beLOW;
 # outsidesink value>=d means its previous d-translate must beHIGH.
 lows={p-d:('selected_predecessor',p)for p in S+T};highs={p:('selected_frontier',p)for p in S+T}
 for t in T:
  for g in odd:
   x=t-g
   if x not in SS:lows.setdefault(x,('outside_source',t,g))
 for s in S:
  for g in odd:
   x=s+g
   if x not in TT:highs.setdefault(x-d,('outside_sink_previous_translate',s,g))
 # Actual lower closure, no numeric averaging or shadow relaxation.
 a=[-10*max(w)]*d;arg=[None]*d
 for y in lows:
  for r in range(d):
   val=(y-w[(y-r)%d])//d+1
   if val>a[r]:a[r]=val;arg[r]=y
 conflicts=[]
 for x,tag in highs.items():
  if x<x%d+d*a[x%d]:
   y=arg[x%d];delta=y-x;assert delta>=w[delta%d]
   conflicts.append(dict(high=x,high_reason=tag,low=y,low_reason=lows[y],helddifference=delta,apery=w[delta%d],uses_only_d_R=delta//R>=0 and any((delta-k*R)%d==0 for k in range(delta//R+1))))
 if conflicts:return dict(d=d,n=n,K=K,lo=lo,status='forced_neighbor_conflict',count=len(conflicts),examples=conflicts[:6])
 colors=[g for g in odd if lo<=g<lo+2*n];p=A.hard_order(S,T,colors)
 out=P.complete(d,gens,w,S+T,p,odd,counts=a)
 return dict(d=d,n=n,K=K,lo=lo,abstract=A.literal(S,T,colors,p),**out)
if __name__=='__main__':
 import sys,json
 rows=[run(d)for d in(tuple(map(int,sys.argv[1:]))or(32,64,128,256,512,1024,2048))]
 for r in rows:print({k:v for k,v in r.items()if k not in('counts','source','output')},flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
