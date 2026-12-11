"""One full original-input law with a genuine finite coupled L1 contraction bank."""
from itertools import product
from collections import Counter
from fractions import Fraction
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json
s=spec_from_file_location('o','scratch-agent-oct27-joint-geometry-odd-base-orbits.py');o=module_from_spec(s);s.loader.exec_module(o)

def parameters(K):return list(product(*(range(1<<max(0,K-j-1)) for j in range(K))))
def period(K,E):
 q=1<<K;return tuple(i+q*sum((1-2*((i>>j)&1))*E[j] for j in range(K)) for i in range(q))
def couplings(K,params):
 ix={E:j for j,E in enumerate(params)};out=[]
 for j in range(K):
  for ell in range(K-j-1):
   delta=1<<ell;pairs=[]
   for i,E in enumerate(params):
    if not(E[j]>>ell&1):
     F=list(E);F[j]+=delta;pairs.append((i,ix[tuple(F)]))
   out.append((j,ell,delta,pairs))
 return out

def bank(arrays,cp,n,q):
 return sum((Fraction(sum(sum(abs(x-y) for x,y in zip(arrays[a],arrays[b])) for a,b in pairs),len(pairs)*n*q*delta) for j,l,delta,pairs in cp),Fraction())
def rawpass(raw,ranks,g):
 W=C=0
 for root in range(g,len(raw)):
  at=root;value=raw[root];rv=ranks[root]
  while at>=g:
   C+=1;assert (raw[at-g]<value)==(ranks[at-g]<rv)
   if raw[at-g]<value:break
   raw[at]=raw[at-g];ranks[at]=ranks[at-g];at-=g;W+=1
  raw[at]=value;ranks[at]=rv
 return W,C,max(0,len(raw)-g)

def periodic_case(K,word):
 q=1<<K;params=parameters(K);cp=couplings(K,params);arr=[period(K,E) for E in params];Phi=bank(arr,cp,q,q);assert Phi==K*(K-1)//2;events=[]
 for g in word:
  out=[];W=0
  for v in arr:
   z,w=o.infinite_pass(v,g);out.append(z);W+=w
  pn=bank(out,cp,q,q);assert pn<=Phi
  events.append(dict(g=g,bank_before=[Phi.numerator,Phi.denominator],bank_after=[pn.numerator,pn.denominator],mean_move_density=[W,len(params)*q],observed_drop_over_one_plus_cost=float(Phi-pn)/(1+W/(len(params)*q))))
  arr=out;Phi=pn
 assert Phi==0
 return dict(K=K,q=q,samples=len(params),word=word,events=events)

def finite_case(K):
 q=1<<K;n=64*K*K*q**3;params=parameters(K);cp=couplings(K,params);D=q*q;arrays=[];rankarrays=[]
 for E in params:
  v=period(K,E);raw=[v[i%q]+q*(i//q) for i in range(n)];assert sum(raw)==n*(n-1)//2
  assert max(abs(x-i) for i,x in enumerate(raw))<=D
  order={x:j for j,x in enumerate(sorted(raw))};ranks=[order[x] for x in raw];arrays.append(raw);rankarrays.append(ranks)
 Phi=bank(arrays,cp,n,q);assert Phi==K*(K-1)//2
 word=([7,3,1] if K==2 else [31,13,7,3,1]);events=[];stats=Counter()
 for g in word:
  W=C=S=0
  for raw,ranks in zip(arrays,rankarrays):
   w,c,s=rawpass(raw,ranks,g);W+=w;C+=c;S+=s
   assert max(abs(x-i) for i,x in enumerate(raw))<=D
  pn=bank(arrays,cp,n,q);assert pn<=Phi
  events.append(dict(g=g,bank_before=[Phi.numerator,Phi.denominator],bank_after=[pn.numerator,pn.denominator],actual_moves=W,actual_comparisons=C,actual_scans=S))
  Phi=pn;stats.update(moves=W,comparisons=C,scans=S)
 for raw,ranks in zip(arrays,rankarrays):
  assert ranks==list(range(n))
  assert all(raw[i]==i for i in range(D,n-D))
 assert Phi<=Fraction(1,8*K)
 return dict(K=K,q=q,n=n,source_count=len(params),word=word,final_bank=[Phi.numerator,Phi.denominator],**stats,events=events)
def main():
 rows=[periodic_case(3,[5,3,10,10,5,2,9,1]),periodic_case(4,[11,25,5,3,30,4,14,21,30,1]),periodic_case(5,[35,3,15,24,56,1])]
 finite=[]
 for K in (2,3):finite.append(finite_case(K))
 Path('scratch-agent-oct27-joint-geometry-coupled-raw-bank-audit.json').write_text(json.dumps(dict(periodic=rows,finite=finite,scope='Exact rational all-history coupled bank. Conditional perpass cost bound remains unproved; no asymptotic rate inferred.'),indent=2),encoding='utf-8')
 print(json.dumps(dict(periodic_histories=len(rows),finite=[{k:r[k] for k in ('K','n','source_count','moves','comparisons','scans','final_bank')} for r in finite])))
if __name__=='__main__':main()
