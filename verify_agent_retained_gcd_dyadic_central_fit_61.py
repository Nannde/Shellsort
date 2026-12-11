"""Arithmetic central-window audit and independent exact binary q-chain counts."""
import json
from pathlib import Path

def main():
    M,d,r=32768,8,128;p,h,q=M+1,M-5,M-55
    assert M&(M-1)==0 and M%(4*d)==0
    assert p%d==q%d==1 and h%d==3
    assert p%3==h%3==0 and q%3==1
    assert M>=16*d*r and (p-q)*r<=2*M
    assert 3*q-h>=2*(p-q)
    assert M<=8*r*(M-q)<=3*M
    assert 2*q>=M and 16*p<=17*M and 16*h<=17*M
    rows=[]
    for L in (1,2,4,8):
        # All q chains have length 3L. Count each of the three start phases
        # directly, then multiply by the number of physical chain starts.
        counts=[];farcounts=[]
        for phase in range(3):
            chain=[int((phase+j)%3==0) for j in range(3*L)]
            counts.append(sum(chain[i]>chain[j] for i in range(3*L) for j in range(i+1,3*L)))
            farcounts.append(sum(chain[i]>chain[j] for i in range(3*L) for j in range(i+3,3*L)))
        multiplicities=[(q+2-phase)//3 for phase in range(3)]
        W=sum(a*b for a,b in zip(multiplicities,counts))
        far=sum(a*b for a,b in zip(multiplicities,farcounts))
        assert W==q*L*L+L and far==q*(L-1)**2+(L-1)
        rows.append(dict(L=L,N=3*q*L,shifts=W,far_shifts=far))
    audit=dict(M=M,d=d,r=r,p=p,h=h,q=q,delta=p-q,A=3*q-h,
        central_loss=M-q,central_loss_lower=M//(8*r),central_loss_upper=3*M//(8*r),
        all_arithmetic_checks_passed=True,rows=rows,
        scope='Two retained gaps only; complete older-prefix compatibility not claimed.')
    Path('scratch-agent-retained-gcd-dyadic-central-fit-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
