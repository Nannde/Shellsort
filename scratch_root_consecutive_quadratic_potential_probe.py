"""Search for a uniform-degree symbolic potential; satisfiability is not an all-k proof."""
import json
from fractions import Fraction
from pathlib import Path
import z3
from scratch_root_consecutive_gap_density_probe import graph

def probe(k):
 states,edges=graph(k,k+1);s=z3.Solver();s.set(timeout=20000)
 C=z3.Real('C');L=[z3.Real(f'L{r}') for r in range(k)];F=[z3.Real(f'F{r}') for r in range(k)]
 s.add(sum(L)==0,F[0]==0)
 def phi(a):
  S=sum(a);Q=k*sum(x*x for x in a)-S*S
  return C*Q+sum(L[r]*a[r] for r in range(k))+F[S%k]
 rate=z3.RealVal(f'{k*k-1}/6')
 for i,j,g in edges:s.add(g<=rate+phi(states[j])-phi(states[i]))
 for t in range(k):s.add(phi(tuple(int(r<t) for r in range(k)))==0)
 out=dict(k=k,result=str(s.check()))
 if out['result']=='sat':
  m=s.model();out.update(C=str(m[C]),L=[str(m[x]) for x in L],F=[str(m[x]) for x in F])
 return out
if __name__=='__main__':
 for k in range(2,8):print(json.dumps(probe(k)),flush=True)
