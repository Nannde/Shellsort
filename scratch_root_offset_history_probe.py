"""Actual periodic histories with one offset mixing column; no general bound."""
from fractions import Fraction as F
from verify_agent_affine_closed_cost_61 import closed


if __name__=='__main__':
    for m in (1,2,4,8,16):
        r=4*m+1;b=r+1
        for R in (2,4,8,16):
            P=b**R
            v=[(P-1)*((r-1)//2-s) for s in range(r)]
            Ltot=0;fees=[]
            for j in range(R,-1,-1):
                q=b**j
                v,L,_=closed(v,m*(q+1));Ltot+=L
                v,J,_=closed(v,q);Ltot+=J
                fees.append(str(F(L+J,r)))
            assert v==[0]*r
            print(dict(r=r,R=R,total=str(F(Ltot,r)),per_level=str(F(Ltot,r*R)),last=fees[-5:]),flush=True)
