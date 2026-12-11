"""Independent exact checks for the all-k, all-t nonconsecutive cubic proof."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations_with_replacement
import hashlib,json,math,random
import sympy as s
ROOT=Path(__file__).resolve().parent

def powsum(p,x):return [x,x*(x+1)/2,x*(x+1)*(2*x+1)/6,x*x*(x+1)*(x+1)/4][p]
def interval(p,lo,hi):return powsum(p,hi)-powsum(p,lo-1)

def symbolic():
 data=json.loads((ROOT/'scratch-agent-nonconsecutive-certificate.json').read_text())
 k,t,a,b,d,m,c,z,T,ell,h,B,i=s.symbols('k t a b d m c z T ell h B i')
 D=k*(t*t*k*k-1)
 def A0(lo,hi):return t*k*k*interval(0,lo,hi)-(t*k-1)*interval(1,lo,hi)
 def A1(lo,hi):return t*k*k*interval(1,lo,hi)-(t*k-1)*interval(2,lo,hi)
 def A2(lo,hi):return t*k*k*interval(2,lo,hi)-(t*k-1)*interval(3,lo,hi)
 Lcoef=[k*k*t,2*k*k*t*t-3*k*t-1,-2*k*t*t+2*t]
 def Lj(j,lo,hi):return sum(v*interval(q+j,lo,hi) for q,v in enumerate(Lcoef))
 S=powsum(1,k-1)-b*c-d*k
 second=A2(1,k-1)-2*c*A1(a+1,a+b)+c*c*A0(a+1,a+b)-2*k*A1(a+b+1,k-1)+k*k*A0(a+b+1,k-1)
 linear=Lj(1,1,k-1)-c*Lj(0,a+1,a+b)-k*Lj(0,a+b+1,k-1)
 pos=powsum(1,a)+powsum(1,a+b)-powsum(1,m)-(a+b-m)*c
 Q=s.expand((D*(k*k-1)/6+t*(t*k+1)*S*S-t*second+linear-D*pos).subs(d,k-1-a-b))
 subs={'internal':{k:a+d+ell+h+2,b:ell+h+1,m:a+ell,c:a+ell+z,t:T+1},'lower':{k:a+B+d+2,b:B+1,m:a,c:a*z,t:T+1},'upper':{k:a+B+d+2,b:B+1,m:a+B+1,c:a+B+1+(d+1)*z,t:T+1}}
 sym={str(x):x for x in (a,d,ell,h,B,T)};count=0
 for row in data['cases']:
  coeff=[]
  for terms in row['bernstein_terms']:
   P=0
   for term in terms:
    assert term['numerator']>0 and term['denominator']>0
    mon=s.Rational(term['numerator'],term['denominator'])
    for name,power in zip(row['variables'],term['powers']):
     assert power>=0;mon*=sym[name]**power
    P+=mon;count+=1
   coeff.append(P)
  assert s.expand(coeff[0]*(1-z)**2+2*coeff[1]*z*(1-z)+coeff[2]*z*z-Q.subs(subs[row['case']],simultaneous=True))==0
 A=t*k*k-(t*k-1)*i
 L=-2*i*i*k*t*t+2*i*i*t+2*i*k*k*t*t-3*i*k*t-i+k*k*t
 diag=1/(k*(t*k-1))-1/(2*(t*k-1))-(k-2*i)/(2*k*(t*k+1))
 linear=2*i*(k-i)/k**2+(k-2*i)**2/(2*k*k*(t*k+1))+(k-2*i)/(2*k*(t*k-1))
 assert s.factor(diag-((t*k+1)-A)/D)==0
 assert s.factor(linear-L/D)==0
 assert s.factor(2/(k*(t*k-1))-2*(t*k+1)/D)==0
 return dict(symbolic_cases=3,positive_monomials=count,symbolic_edge_coefficients=3)

def potential_num(a,t):
 k=len(a);b=[k*a[i]+i for i in range(k)];U=V=0
 for d in range(1,k):
  ds=[b[i]-b[(i+d)%k] for i in range(k)]
  U+=d*(k-d)*sum(x*x for x in ds);V+=(k-2*d)*sum(x**3 for x in ds)
 Z=[k*x-sum(b) for x in b]
 return -6*k*((t*k)**2-1)*U-k*(t*k-1)*V+2*(t*k+1)*sum(x**3 for x in Z)

def Q(k,t,n):
 D=k*((t*k)**2-1)
 return F(D*t*(k*k-1),6)+(t*k+1)*sum(n)**2-sum((t*k*k-(t*k-1)*i)*v*v for i,v in enumerate(n,1))+sum((-2*i*i*k*t*t+2*i*i*t+2*i*k*k*t*t-3*i*k*t-i+k*k*t)*v for i,v in enumerate(n,1))-D*sum(max(0,v) for v in n)

def edge(k,t,y):
 a=[0]+[t*i-v for i,v in enumerate(y,1)];b=a.copy();b[0]+=1
 D=k*((t*k)**2-1);den=12*k**5*((t*k)**2-1);G=sum(max(0,v) for v in a[1:])
 q=Q(k,t,a[1:]);delta=potential_num(b,t)-potential_num(a,t)
 assert q>=0 and q==F(D*t*(k*k-1),6)+F(delta,12*k**4)-D*G
 assert F(den*t*(k*k-1),6)+delta>=den*G
 return a

def main():
 checks=symbolic();checks.update(integer_bridges=0,random_large_edges=0,symmetries=0,terminal_cancellations=0)
 for k in range(2,9):
  for t in range(1,7):
   if math.comb(t*k+k-1,k-1)>30000:continue
   for y in combinations_with_replacement(range(t*k+1),k-1):
    edge(k,t,y);checks['integer_bridges']+=1
 rng=random.Random(20261011)
 for _ in range(250):
  k=rng.randrange(2,50);t=rng.randrange(1,35);y=sorted(rng.randrange(t*k+1) for _ in range(k-1));a=edge(k,t,y)
  assert potential_num(a,t)==potential_num([a[-1]+1]+a[:-1],t);checks['symmetries']+=1;checks['random_large_edges']+=1
 for k in range(2,40):
  for t in (1,2,5,17):
   origin=potential_num([0]*k,t)
   for r in range(k):
    assert potential_num([int(i<r) for i in range(k)],t)==origin;checks['terminal_cancellations']+=1
 names=['scratch-agent-nonconsecutive-build.py','scratch-agent-nonconsecutive-certificate.json','scratch-agent-nonconsecutive-verify.py','scratch-agent-nonconsecutive-proof.md']
 result=dict(all_checks_passed=True,checks=checks,all_integer_k_ge_2_t_ge_1_proved=True,lean_verified=False,global_optimality_claimed=False,hashes={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names if (ROOT/n).exists()})
 (ROOT/'scratch-agent-nonconsecutive-audit.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':main()
