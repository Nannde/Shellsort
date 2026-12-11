from fractions import Fraction as F
import json

def Q(k,y):
 n=[F(i)-y[i-1] for i in range(1,k)]
 D=k*(k*k-1);S=sum(n)
 return F(D*(k*k-1),6)+(k+1)*S*S-sum((k*k-(k-1)*i)*x*x for i,x in enumerate(n,1))+sum((k*k+(2*k*k-3*k-1)*i-2*(k-1)*i*i)*x for i,x in enumerate(n,1))-D*sum(max(0,x) for x in n)

def probe(k):
 best=F(0);arg=None
 for a in range(k-1):
  for b in range(1,k-a):
   # y=0^a,c^b,k^(k-1-a-b). Check piecewise quadratic minima in c.
   def value(c):return Q(k,[F(0)]*a+[c]*b+[F(k)]*(k-1-a-b))
   for lo in range(k):
    z0=value(F(lo));z1=value(F(lo)+F(1,2));z2=value(F(lo+1))
    A=2*(z2-2*z1+z0);B=z2-z0-A
    cand=[F(lo),F(lo+1)]
    if A>0:
     t=-B/(2*A)
     if 0<t<1:cand.append(F(lo)+t)
    for c in cand:
     v=value(c)
     if v<best:best,arg=v,(a,b,str(c))
 return dict(k=k,minQ=str(best),arg=arg)
if __name__=='__main__':
 for k in range(2,21):
  out=probe(k);print(json.dumps(out),flush=True)
  if out['arg']:break
