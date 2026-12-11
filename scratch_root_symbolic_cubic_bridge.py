import sympy as s
k,a,b,d,m,c,i=s.symbols('k a b d m c i')
A=lambda i:k*k-(k-1)*i
L=lambda i:k*k+(2*k*k-3*k-1)*i-2*(k-1)*i*i
summ=lambda f,lo,hi:s.summation(f(i),(i,lo,hi))
S=k*(k-1)/2-b*c-d*k
quad=summ(lambda i:A(i)*i*i,1,k-1)+summ(lambda i:A(i)*(-2*c*i+c*c),a+1,a+b)+summ(lambda i:A(i)*(-2*k*i+k*k),a+b+1,k-1)
linear=summ(lambda i:L(i)*i,1,k-1)-c*summ(L,a+1,a+b)-k*summ(L,a+b+1,k-1)
positive=a*(a+1)/2+((a+b)*(a+b+1)-m*(m+1))/2-(a+b-m)*c
Q=k*(k*k-1)**2/6+(k+1)*S*S-quad+linear-k*(k*k-1)*positive
Q=s.factor(Q.subs(d,k-1-a-b))
print('generic=',Q)
l,h,t=s.symbols('l h t')
internal=s.factor(Q.subs({b:l+h+1,k:a+d+l+h+2,m:a+l,c:a+l+t},simultaneous=True))
print('internal=',s.factor(internal))
P=s.Poly(internal,t)
C0=s.factor(P.nth(0));C1=s.factor(P.nth(1));C2=s.factor(P.nth(2))
print('t0=',C0)
print('t1=',s.factor(C0+C1+C2))
print('curvature=',C2)
# Bernstein quadratics b0(1-t)^2+2b1t(1-t)+b2t^2.
for name,p in [('B0',C0),('B1',C0+C1/2),('B2',C0+C1+C2)]:
 p=s.factor(p);poly=s.Poly(p,a,d,l,h);neg=[(powers,coef) for powers,coef in poly.terms() if coef<0]
 print(name,p,'negative coefficients',neg)
