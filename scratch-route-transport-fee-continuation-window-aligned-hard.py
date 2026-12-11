"""All actual child orders + aligned Gray hard biclique numeric completion."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec

def module(n,f):
 s=spec_from_file_location(n,Path(__file__).with_name(f));m=module_from_spec(s);s.loader.exec_module(m);return m
P=module('P','scratch-route-transport-fee-continuation-window-hard-periodic.py')
A=module('A','scratch-route-entropy-fee-continuation-adapted-hard.py')

def run(d):
 R=d+1;child=P.W.build(d//2,R,'gray');C=child['conductor'];K=max(C,R);gens=[d,R]+[2*g for g in child['word']];w=[r*R for r in range(d)]
 for h in gens[2:]:w=[min(w[r],h+w[(r-h)%d])for r in range(d)]
 full=P.W.build(d,R,'gray');odd=[g for g in full['word']if g%2];best=None
 n=2
 while n<=d//2:
  for lo in range(K,K+d-2*n+2):
   if not lo%2:continue
   # Color residue a=(g-1)/2; a dyadic aligned block is exact recursive Gray.
   if ((lo-1)//2)%n:continue
   vals=list(range(lo,lo+2*n,2))
   if any(g>=w[g%d]for g in vals):continue
   colors=[g for g in odd if lo<=g<lo+2*n];assert len(colors)==n
   m=n//2;S=[2*i for i in range(m)];T=[lo+2*(m-1+j)for j in range(m)]
   perm=A.hard_order(S,T,colors);expected=A.literal(S,T,colors,perm)
   out=P.complete(d,gens,w,S+T,perm,odd)
   record=dict(d=d,n=n,lo=lo,K=K,expected_biclique=expected,**out)
   if best is None or (record['status']=='actualnumeric_periodic'and record['rho']>best.get('rho',-1)):best=record
  n*=2
 if best is None:best=dict(d=d,status='noalignedblock')
 print({k:v for k,v in best.items()if k not in('source','output','counts')},flush=True);return best
if __name__=='__main__':
 import json,sys
 rows=[run(d)for d in(tuple(map(int,sys.argv[1:]))or(16,32,64,128,256,512,1024))]
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
