"""Diagnostic only: a new nondivisor offset column on the canonical affine source."""
from fractions import Fraction as F
from verify_agent_affine_closed_cost_61 import closed


if __name__=='__main__':
    for m in (1,2,3,4,6,8,12,16):
        r=4*m+1;b=r+1;R=5;P=b**R
        v=[(P-1)*((r-1)//2-s) for s in range(r)]
        h=m*(P+1);q=P//b
        out,L,S=closed(v,h)
        z,J,T=closed(out,q)
        original=closed(v,q)[1]
        print(dict(r=r,anchor=F(L,r),next=F(J,r),old=F(original,r),
                   amp=F(max(out)-min(out),max(v)-min(v))),flush=True)
