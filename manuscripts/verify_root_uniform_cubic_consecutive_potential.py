"""All-parameter symbolic certificate plus independent exact arithmetic and actual orbits."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations_with_replacement
import hashlib,json,random
import sympy as s
ROOT=Path(__file__).resolve().parent

def potential_num(a):
 k=len(a);b=[k*a[i]+i for i in range(k)];U2=U3=0
 for d in range(1,k):
  dif=[b[i]-b[(i+d)%k] for i in range(k)]
  U2+=d*(k-d)*sum(v*v for v in dif)
  U3+=(k-2*d)*sum(v**3 for v in dif)
 Z=[k*v-sum(b) for v in b]
 return -6*k*(k*k-1)*U2-k*(k-1)*U3+2*(k+1)*sum(v**3 for v in Z)

def bridge_Q(k,y):
 n=[F(i)-v for i,v in enumerate(y,1)];D=k*(k*k-1);S=sum(n)
 return F(D*(k*k-1),6)+(k+1)*S*S-sum((k*k-(k-1)*i)*v*v for i,v in enumerate(n,1))+sum(
  (k*k+(2*k*k-3*k-1)*i-2*(k-1)*i*i)*v for i,v in enumerate(n,1))-D*sum(max(0,v) for v in n)

def power_sum(p,x):
 return [x,x*(x+1)/2,x*(x+1)*(2*x+1)/6,x*x*(x+1)*(x+1)/4][p]
def range_sum(p,lo,hi):return power_sum(p,hi)-power_sum(p,lo-1)

def symbolic_check():
 data=json.loads((ROOT/'scratch-root-uniform-cubic-symbolic-certificate.json').read_text(encoding='utf-8'))
 k,a,b,d,m,c,t,ell,h,B=s.symbols('k a b d m c t ell h B')
 def A0(lo,hi):return k*k*range_sum(0,lo,hi)-(k-1)*range_sum(1,lo,hi)
 def A1(lo,hi):return k*k*range_sum(1,lo,hi)-(k-1)*range_sum(2,lo,hi)
 def A2(lo,hi):return k*k*range_sum(2,lo,hi)-(k-1)*range_sum(3,lo,hi)
 def L0(lo,hi):return k*k*range_sum(0,lo,hi)+(2*k*k-3*k-1)*range_sum(1,lo,hi)-2*(k-1)*range_sum(2,lo,hi)
 def L1(lo,hi):return k*k*range_sum(1,lo,hi)+(2*k*k-3*k-1)*range_sum(2,lo,hi)-2*(k-1)*range_sum(3,lo,hi)
 total=power_sum(1,k-1)-b*c-d*k
 second=A2(1,k-1)-2*c*A1(a+1,a+b)+c*c*A0(a+1,a+b)-2*k*A1(a+b+1,k-1)+k*k*A0(a+b+1,k-1)
 linear=L1(1,k-1)-c*L0(a+1,a+b)-k*L0(a+b+1,k-1)
 positive=power_sum(1,a)+power_sum(1,a+b)-power_sum(1,m)-(a+b-m)*c
 Q=s.expand((k*(k*k-1)**2/6+(k+1)*total*total-second+linear-k*(k*k-1)*positive).subs(d,k-1-a-b))
 substitutions={
  'internal':{k:a+d+ell+h+2,b:ell+h+1,m:a+ell,c:a+ell+t},
  'lower':{k:a+B+d+2,b:B+1,m:a,c:a*t},
  'upper':{k:a+B+d+2,b:B+1,m:a+B+1,c:a+B+1+(d+1)*t},
 }
 symbols={str(v):v for v in (a,d,ell,h,B)}
 checked=0
 for row in data['cases']:
  coeff=[]
  for terms in row['bernstein_terms']:
   expr=0
   for term in terms:
    assert term['numerator']>0 and term['denominator']>0
    monomial=s.Rational(term['numerator'],term['denominator'])
    for name,power in zip(row['variables'],term['powers']):
     assert power>=0;monomial*=symbols[name]**power
    expr+=monomial;checked+=1
   coeff.append(expr)
  E=coeff[0]*(1-t)**2+2*coeff[1]*t*(1-t)+coeff[2]*t*t
  assert s.expand(E-Q.subs(substitutions[row['case']],simultaneous=True))==0
 # Verify all symbolic edge-difference coefficients, independently of plateau positivity.
 i=s.symbols('i')
 diag=1/(k*(k-1))-1/(2*(k-1))-(k-2*i)/(2*k*(k+1))
 expected=(k+1-(k*k-(k-1)*i))/(k*(k*k-1))
 assert s.factor(diag-expected)==0
 linear=2*i*(k-i)/k**2-(k-2*i)*i/(k*k*(k+1))+(k-2*i)/(2*k*(k+1))+1/k-i/(k*(k-1))-(k-2)/(2*k*(k-1))
 expected=(k*k+(2*k*k-3*k-1)*i-2*(k-1)*i*i)/(k*(k*k-1))
 assert s.factor(linear-expected)==0
 assert s.factor(2/(k*(k-1))-2*(k+1)/(k*(k*k-1)))==0
 return dict(symbolic_cases=3,positive_monomials=checked,symbolic_edge_coefficient_checks=3)

def insert(x,q=1):
 x=list(x);w=0
 for i in range(q,len(x)):
  v=x[i];j=i
  while j>=q and x[j-q]>v:x[j]=x[j-q];j-=q;w+=1
  x[j]=v
 return x,w

def main():
 checks=symbolic_check()
 checks.update(integer_bridges=0,random_large_arity_edges=0,cyclic_symmetries=0,
               terminal_cancellations=0,actual_insertion_inputs=0)
 for k in range(2,9):
  D=k*(k*k-1);den=12*(k-1)*k**5*(k+1)
  for y in combinations_with_replacement(range(k+1),k-1):
   a=[0]+[i-y[i-1] for i in range(1,k)];b=a.copy();b[0]+=1
   G=sum(max(0,x) for x in a[1:])
   Q=bridge_Q(k,list(map(F,y)))
   assert Q>=0
   assert Q==F(D*(k*k-1),6)+F(potential_num(b)-potential_num(a),12*k**4)-D*G
   assert den*(k*k-1)//6+potential_num(b)-potential_num(a)>=den*G
   checks['integer_bridges']+=1
 rng=random.Random(20261011)
 for _ in range(160):
  k=rng.randrange(2,81);y=sorted(rng.randrange(k+1) for _ in range(k-1))
  a=[0]+[i-y[i-1] for i in range(1,k)];b=a.copy();b[0]+=1
  den=12*(k-1)*k**5*(k+1);G=sum(max(0,v) for v in a[1:])
  assert den*(k*k-1)//6+potential_num(b)-potential_num(a)>=den*G
  shifted=[a[-1]+1]+a[:-1]
  assert potential_num(a)==potential_num(shifted);checks['cyclic_symmetries']+=1
  checks['random_large_arity_edges']+=1
 for k in range(2,51):
  origin=potential_num([0]*k)
  for rem in range(k):
   assert potential_num([int(i<rem) for i in range(k)])==origin
   checks['terminal_cancellations']+=1
 for k in range(2,31):
  for t in (k-1,k+3,3*k):
   x=[k*a-(k-1)*r for a in range(t) for r in range(k)];N=len(x)
   out,W=insert(x)
   assert out==sorted(x)
   assert W==F(N*(k*k-1),6)-F(k*(k*k-1)*(k-2),24)
   assert W<=F(N*(k*k-1),6);checks['actual_insertion_inputs']+=1
 old=['scratch-root-quadratic-potential-separation.md','scratch-root-consecutive-gap-quadratic-congestion.md']
 names=['scratch-root-uniform-cubic-consecutive-potential.md',
        'build_root_uniform_cubic_symbolic_certificate.py',
        'scratch-root-uniform-cubic-symbolic-certificate.json',
        'verify_root_uniform_cubic_consecutive_potential.py']
 result=dict(all_checks_passed=True,all_integer_arities_proved=True,proof_method='fixed-sum concavity and exact nonnegative Bernstein coefficients',
             checks=checks,lean_verified=False,global_shellsort_optimality_claimed=False,
             hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names},
             unchanged_dependency_hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in old})
 (ROOT/'scratch-root-uniform-cubic-consecutive-potential-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(result))
if __name__=='__main__':main()
