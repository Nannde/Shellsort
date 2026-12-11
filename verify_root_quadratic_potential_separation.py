"""Exact six-edge dual and thirty-edge quadratic certificate; no numerical solver."""
from pathlib import Path
from itertools import product
import hashlib,json
ROOT=Path(__file__).resolve().parent

def good(a):return a[1]<=a[0]+1 and a[2]<=a[1]+1 and a[0]<=a[2]+2
def norm(a):return tuple(v-min(a) for v in a)
def features(a):
 return ((a[0]-a[1])**2,(a[0]-a[2])**2,(a[1]-a[2])**2,a[0]-a[2],a[1]-a[2])
def phase(a):return sum(a)%3
def phi12(a):
 f=features(a)
 return -3*sum(f[:3])+2*(a[0]+a[1]-2*a[2])+(0,4,2)[phase(a)]
def psi18(a):
 x=a[0]-a[2];y=a[1]-a[2]
 return 4*x**3+2*y**3-3*x*x*y-12*x*x-15*y*y+15*x*y-6*x-7*y+(0,-4,-2)[phase(a)]
def fee(a,r):
 return sum(max(0,a[s]-a[r]-(s<r)) for s in range(3) if s!=r)
def main():
 states={a for a in product(range(4),repeat=3) if min(a)==0 and good(a)}
 edges={}
 for a in states:
  for r in range(3):
   b=list(a);b[r]+=1
   if good(b):
    b=norm(b);assert b in states;edges[(a,b)]=fee(a,r)
 assert len(states)==15 and len(edges)==30
 paths=[
  [(0,1,1),(0,1,2),(0,0,1)],
  [(2,0,1),(3,0,1),(2,0,0)],
  [(2,2,0),(2,3,0),(1,2,0)]]
 total=0
 for a,b,c in paths:
  assert edges[(a,b)]==0 and edges[(b,c)]==3
  total+=edges[(a,b)]+edges[(b,c)]
 assert total==9
 assert [sum(features(p[2])[j]-features(p[0])[j] for p in paths) for j in range(5)]==[0]*5
 assert sorted(phase(p[0]) for p in paths)==sorted(phase(p[2]) for p in paths)==[0,1,2]
 for (a,b),g in edges.items():assert 12*g<=18+phi12(b)-phi12(a)
 for (a,b),g in edges.items():assert 18*g<=24+psi18(b)-psi18(a)
 for nmod in range(3):assert phi12(tuple(int(r<nmod) for r in range(3)))==0
 assert [psi18(tuple(int(r<nmod) for r in range(3))) for nmod in range(3)]==[0,-18,-24]
 prior=ROOT/'scratch-root-three-four-static-table-audit.json'
 sharp=json.loads(prior.read_text(encoding='utf-8'))
 assert sharp['all_checks_passed'] and sharp['edge_inequalities']==30
 names=['scratch-root-quadratic-potential-separation.md',
        'verify_root_quadratic_potential_separation.py','scratch-root-three-four-static-table-audit.json']
 out=dict(all_checks_passed=True,admissible_states=15,actual_edges=30,
          dual_edges=6,dual_move_sum=9,dual_feature_difference=[0]*5,
          best_class_coefficient='3/2',true_local_coefficient='4/3',
          minimum_polynomial_degree_in_stated_class=3,
          cubic_edge_inequalities=30,cubic_terminal_numerators=[0,-18,-24],
          numeric_solver_used=False,all_potentials_excluded=False,lean_verified=False,
          hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names})
 (ROOT/'scratch-root-quadratic-potential-separation-audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(out))
if __name__=='__main__':main()
