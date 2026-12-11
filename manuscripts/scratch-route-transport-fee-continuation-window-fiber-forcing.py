"""CNF clause widths and implication propagation of real anchor inverse fibers."""
from pathlib import Path
from itertools import product
import json

def analyze(y,g,R):
 q=len(y);clauses=[];empty=False
 def old(i):return y[i%q]+q*(i//q)
 # Pair matching clauses and old-output sorting.
 for r in range(q):
  s=(r-g)%q;clauses.append(((r,False),(s,False)))
  if old(r)>=old(r+g):clauses.append(((r,False),))
 for r in range(q):
  j=r+R;rr=j%q;lift=j//q;variables=sorted(set((r,(r-g)%q,rr,(rr-g)%q)))
  def value(i,assignment):
   return old(i+g)if assignment[i%q]else old(i-g)if assignment[(i-g)%q]else old(i)
  good=[]
  for bits in product((False,True),repeat=len(variables)):
   a=dict(zip(variables,bits))
   if a[r]and a[(r-g)%q]or a[rr]and a[(rr-g)%q]:continue
   if value(r,a)<value(j,a):good.append(a)
  # Every local implication, with already impossible matching choices as
  # don't-cares; local variable count is at most4, so enumerate81 clauses.
  for signs in product((None,False,True),repeat=len(variables)):
   clause=tuple((v,sign)for v,sign in zip(variables,signs)if sign is not None)
   if not clause:continue
   if all(any(case[v]==sign for v,sign in clause)for case in good):clauses.append(clause)
 # Minimal clauses preserve exact Boolean formula and show locality; if a
 # smaller forbidden assignment already implies one, remove redundant superset.
 sets=set(frozenset(c)for c in clauses);minimal=sorted((c for c in sets if not any(a<c for a in sets)),key=lambda c:(len(c),sorted(c)))
 assignment={};steps=[]
 while True:
  change=False
  for c in minimal:
   if any(v in assignment and assignment[v]==value for v,value in c):continue
   unresolved=[(v,value)for v,value in c if v not in assignment]
   if not unresolved:return dict(q=q,g=g,status='unit_conflict',steps=steps)
   if len(unresolved)==1:
    v,value=unresolved[0];assignment[v]=value;steps.append((v,value));change=True
  if not change:break
 return dict(q=q,g=g,clauses_by_width={n:sum(len(c)==n for c in minimal)for n in range(1,5)},forced=len(assignment),forcedtrue=sum(assignment.values()),free=q-len(assignment),steps=steps,clauses=[sorted(c)for c in minimal])

if __name__=='__main__':
 from importlib.util import spec_from_file_location,module_from_spec
 s=spec_from_file_location('W',Path(__file__).with_name('scratch-route-entropy-fee-continuation-window-sweep.py'));W=module_from_spec(s);s.loader.exec_module(W)
 import sys
 q=int(sys.argv[1])if len(sys.argv)>1 else 64;y=next(r['source']for r in json.loads(Path('scratch-route-transport-fee-continuation-window-isolation.json').read_text())if r['d']==q)
 prefix=[g for g in W.build(q,q+1)['word']if not g%2];rows=[]
 for g in(prefix[0],prefix[len(prefix)//2],prefix[-1]):
  row=analyze(y,g,q+1);rows.append(row);print({k:v for k,v in row.items()if k not in('steps','clauses')},flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2),encoding='utf8')
