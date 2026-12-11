"""Exact symbolic positivity certificate, with k left symbolic throughout."""
from pathlib import Path
import hashlib,json
import sympy as s

def expression():
 k,a,b,d,m,c,i=s.symbols('k a b d m c i')
 A=lambda i:k*k-(k-1)*i
 L=lambda i:k*k+(2*k*k-3*k-1)*i-2*(k-1)*i*i
 summ=lambda f,lo,hi:s.summation(f(i),(i,lo,hi))
 S=k*(k-1)/2-b*c-d*k
 quadratic=summ(lambda i:A(i)*i*i,1,k-1)
 quadratic+=summ(lambda i:A(i)*(-2*c*i+c*c),a+1,a+b)
 quadratic+=summ(lambda i:A(i)*(-2*k*i+k*k),a+b+1,k-1)
 linear=summ(lambda i:L(i)*i,1,k-1)-c*summ(L,a+1,a+b)-k*summ(L,a+b+1,k-1)
 positive=a*(a+1)/2+((a+b)*(a+b+1)-m*(m+1))/2-(a+b-m)*c
 Q=k*(k*k-1)**2/6+(k+1)*S*S-quadratic+linear-k*(k*k-1)*positive
 return s.factor(Q.subs(d,k-1-a-b)),(k,a,b,d,m,c)

def build():
 Q,(k,a,b,d,m,c)=expression()
 ell,h,t,B=s.symbols('ell h t B')
 cases=[
  ('internal',(a,d,ell,h),{k:a+d+ell+h+2,b:ell+h+1,m:a+ell,c:a+ell+t}),
  ('lower',(a,B,d),{k:a+B+d+2,b:B+1,m:a,c:a*t}),
  ('upper',(a,B,d),{k:a+B+d+2,b:B+1,m:a+B+1,c:a+B+1+(d+1)*t}),
 ]
 out=[]
 for name,variables,sub in cases:
  E=s.expand(Q.subs(sub,simultaneous=True));p=s.Poly(E,t)
  assert p.degree()<=2
  coeff=[p.nth(0),p.nth(0)+p.nth(1)/2,p.nth(0)+p.nth(1)+p.nth(2)]
  assert s.expand(E-(coeff[0]*(1-t)**2+2*coeff[1]*t*(1-t)+coeff[2]*t*t))==0
  data=[]
  for C in coeff:
   poly=s.Poly(s.expand(C),*variables);terms=[]
   for power,value in poly.terms():
    assert value>=0
    if value:
     terms.append(dict(powers=power,numerator=int(s.numer(value)),denominator=int(s.denom(value))))
   data.append(terms)
  out.append(dict(case=name,variables=list(map(str,variables)),bernstein_terms=data,
                  term_counts=[len(row) for row in data]))
 return dict(scope='Symbolic all-k positivity after the fixed-sum concavity reduction.',
             cases=out,all_coefficients_nonnegative=True)

if __name__=='__main__':
 result=build()
 Path('scratch-root-uniform-cubic-symbolic-certificate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(dict(all_coefficients_nonnegative=True,cases=[
  dict(case=c['case'],term_counts=c['term_counts']) for c in result['cases']])))
