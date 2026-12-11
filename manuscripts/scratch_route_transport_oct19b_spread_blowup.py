"""One explicit spread SC22 family; fresh exploratory, no frozen imports."""
from fractions import Fraction
import argparse

def phi(l,r):
 ll=sorted(l,reverse=True);rr=sorted(r)
 return sum(1/max(i+1,j+1) for i,a in enumerate(ll) for j,b in enumerate(rr) if a>b)

def ends_extreme(k,base,largest):
 if k==1:return [base]
 z=list(range(base,base+k))
 if largest:return [z[-1]]+z[:-2]+[z[-2]]
 return [z[0]]+z[2:]+[z[1]]

def build(m,b,extra=0):
 h=m*(b-1)+1
 sp=[m*i for i in range(b)]
 tp=list(range(h,h+m*b))
 ss=list(range(h+m*b,h+2*m*b))
 tt=[h+2*m*b+extra+m*i for i in range(b)]
 L=dict(zip(sp,ends_extreme(b,100000,True)))
 L.update(zip(ss,ends_extreme(m*b,200000,True)))
 R=dict(zip(tp,ends_extreme(m*b,10000,False)))
 R.update(zip(tt,ends_extreme(b,20000,False)))
 return L,R,sp,tp,ss,tt

def pot(L,R,sp,tp,ss,tt):
 a=[L[p] for p in sp];b=[R[p] for p in tp];c=[L[p] for p in ss];d=[R[p] for p in tt]
 return phi(a,b+d)+phi(a+c,d)-phi(a,d)

def active(L,R):
 s=set();t=set();e=0
 for p,a in L.items():
  for j,b in R.items():
   if p<=j and a>b:s.add(p);t.add(j);e+=1
 return len(s)+len(t),e

def examine(m,b,extra=0):
 L,R,*banks=build(m,b,extra);p=pot(L,R,*banks);V,E=active(L,R)
 G=GV=W=0.;rows=[]
 for d in range(1,max(R)+1):
  LL=L.copy();RR=R.copy();w=0
  for i,a in L.items():
   j=i+d
   if j in R and a>R[j]:LL[i],RR[j]=R[j],a;w+=1
  if not w:continue
  pp=pot(LL,RR,*banks);vv,ee=active(LL,RR);G+=p-pp;GV+=V-vv;W+=w
  rows.append((d,w,p-pp,V-vv))
 assert W==E
 return dict(m=m,b=b,extra=extra,q=max(R)+1,E=E,V=V,Pi=p,Gpi=G,Gactive=GV,ratioPiActive=(G+GV)/E,rows=rows)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('m',type=int);ap.add_argument('b',type=int);ap.add_argument('--extra',type=int,default=0)
 a=ap.parse_args();z=examine(a.m,a.b,a.extra);z.pop('rows');print(z,flush=True)
