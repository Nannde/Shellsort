"""Probe a potential strictly smaller height on a leading-gap central interval."""
import json
def fees(M,w):
 A=[]
 for e in range(M+1):
  z=e;c=0
  for q in w:
   d=(z+q//2)//q;c+=d;z=abs(z-q*d)
  A.append(c)
 return A
def main():
 for p in range(3,42,2):
  odds=list(range(3,p-2,2))
  for mask in range(1<<len(odds)):
   w=(p,)+tuple(q for i,q in reversed(list(enumerate(odds))) if mask>>i&1)+(1,)
   A=fees(p,w);h=max(A[:p//2+1]);H=max(A[:(p+4)//2+1])
   if h==H:
    t=max(i for i,a in enumerate(A[:p//2+1]) if a==h)
    print(json.dumps(dict(word=w,core_h=h,extended_h=H,last=t,half=p//2,profile=A)));return
  print(json.dumps(dict(p=p,no_counterexample=True)),flush=True)
if __name__=='__main__':main()
