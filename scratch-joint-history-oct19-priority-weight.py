from importlib.machinery import SourceFileLoader
M=SourceFileLoader('sg','scratch-joint-history-oct19-saturated-sg.py').load_module()
from math import log
for h in (8,16,32):
 b,K=M.sg(h);q=len(b)//2;m=2*q;a=[None]*(2*m)
 for i in range(q):
  a[2*i]=b[i];a[m+2*((i-1)%q)+1]=b[q+i];a[2*i+1]=2*q+i;a[m+2*i]=3*q+i
 B,U=M.mat(a,q+1);C,V=M.mat(a,q+2)
 for f in (lambda r:log(r+1),lambda r:r,lambda r:(r+1).bit_length()):
  print(h,sum(f(r) for r,i in C.values())-sum(f(r) for r,i in B.values()),end=';')
 print(flush=True)
