"""Exact non-q-periodic calibration of one zero-production wholeword shadow."""
from fractions import Fraction
from math import prod

def at(x,i):
 k,r=divmod(i,len(x));return x[r]+k*len(x)
def matching(x,g):
 n=len(x);assert all(at(x,i)<at(x,i+k*g) for k in [2,3] for i in range(n))
 L=[at(x,i-g)>x[i] for i in range(n)];R=[x[i]>at(x,i+g) for i in range(n)]
 assert not any(a and b for a,b in zip(L,R))
 return [at(x,i-g) if L[i] else at(x,i+g) if R[i] else x[i] for i in range(n)],sum(L)
x=[3,0,2,1,6,4,7,5];q=4;word=[3,2,3];K=len(x)//q
z=[sum(Fraction(at(x,i+k*q)-k*q,K) for k in range(K)) for i in range(q)]
pert=[z[i]+Fraction(i,100*q) for i in range(q)]
y=[sum((pert[i]-pert[j])//q for j in range(q)) for i in range(q)]
y=[int(v-y[1]) for v in y]
initial_y=y[:];fees=[]
for g in word:
 dx=[at(x,i+q)-x[i] for i in range(len(x))]
 xp,wx=matching(x,g);zp,wz=matching(z,g);yp,wy=matching(y,g)
 dp=[at(xp,i+q)-xp[i] for i in range(len(x))]
 assert prod(dx)==prod(dp)
 assert Fraction(wx,len(x))==Fraction(wz,q)==Fraction(wy,q)
 averaged=[sum(Fraction(at(xp,i+k*q)-k*q,K) for k in range(K)) for i in range(q)]
 assert zp==averaged
 fees.append((g,wx,wz,wy));x=xp;z=zp;y=yp
print(dict(ordinary_original=[3,0,2,1,6,4,7,5],real_average_at_entry=['5/2','0','5/2','1'],integer_shadow=initial_y,wholeword_fees=fees,scope='one exact non-q-periodic positive-action calibration, not a quantitative stability theorem'))
