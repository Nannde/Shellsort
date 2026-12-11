"""Exploratory exact uniform nonconsecutive moment certificate. New scratch only."""
from pathlib import Path
import json
import sympy as s

def expression():
 k,a,b,d,m,c,i,t=s.symbols('k a b d m c i t')
 D=k*(t*t*k*k-1)
 A=lambda i:t*k*k-(t*k-1)*i
 L=lambda i:-2*i*i*k*t*t+2*i*i*t+2*i*k*k*t*t-3*i*k*t-i+k*k*t
 summ=lambda f,lo,hi:s.summation(f(i),(i,lo,hi))
 S=k*(k-1)/2-b*c-d*k
 quadratic=summ(lambda i:A(i)*i*i,1,k-1)+summ(lambda i:A(i)*(-2*c*i+c*c),a+1,a+b)+summ(lambda i:A(i)*(-2*k*i+k*k),a+b+1,k-1)
 linear=summ(lambda i:L(i)*i,1,k-1)-c*summ(L,a+1,a+b)-k*summ(L,a+b+1,k-1)
 positive=a*(a+1)/2+((a+b)*(a+b+1)-m*(m+1))/2-(a+b-m)*c
 Q=D*(k*k-1)/6+t*(t*k+1)*S*S-t*quadratic+linear-D*positive
 return s.factor(Q.subs(d,k-1-a-b)),(k,a,b,d,m,c,t)

def build():
 Q,(k,a,b,d,m,c,t)=expression()
 ell,h,z,B,T=s.symbols('ell h z B T')
 cases=[('internal',(a,d,ell,h,T),{k:a+d+ell+h+2,b:ell+h+1,m:a+ell,c:a+ell+z,t:T+1}),('lower',(a,B,d,T),{k:a+B+d+2,b:B+1,m:a,c:a*z,t:T+1}),('upper',(a,B,d,T),{k:a+B+d+2,b:B+1,m:a+B+1,c:a+B+1+(d+1)*z,t:T+1})]
 out=[]
 for name,variables,sub in cases:
  E=s.expand(Q.subs(sub,simultaneous=True));p=s.Poly(E,z)
  coeff=[p.nth(0),p.nth(0)+p.nth(1)/2,p.nth(0)+p.nth(1)+p.nth(2)]
  assert s.expand(E-(coeff[0]*(1-z)**2+2*coeff[1]*z*(1-z)+coeff[2]*z*z))==0
  data=[]
  for C in coeff:
   poly=s.Poly(s.expand(C),*variables);terms=[]
   neg=[(power,str(value)) for power,value in poly.terms() if value<0]
   print(name,'neg',len(neg),neg[:3],flush=True)
   for power,value in poly.terms():
    assert value>=0
    if value:terms.append(dict(powers=power,numerator=int(s.numer(value)),denominator=int(s.denom(value))))
   data.append(terms)
  out.append(dict(case=name,variables=list(map(str,variables)),bernstein_terms=data,term_counts=[len(row) for row in data]))
 return dict(scope='Symbolic all-k all-t positivity after scaled fixed-sum concavity reduction.',cases=out,all_coefficients_nonnegative=True)
if __name__=='__main__':
 result=build()
 Path('scratch-agent-nonconsecutive-certificate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(dict(all_coefficients_nonnegative=True,cases=[dict(case=c['case'],term_counts=c['term_counts']) for c in result['cases']])))
