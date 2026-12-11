"""Exact finite shift counts for the retained-gcd entropy obstruction."""
import json
from pathlib import Path

def q_inversions(x,q):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+q,len(x),q))

def main():
    rows=[];d,q,p,h=8,25,33,27
    assert p%d==q%d==1 and h%d==3 and 3*q-h>=2*(p-q)
    for L in (1,2,4,8,16):
        n=3*q*L;b=[int(i%3==0) for i in range(n)]
        values=[(n+1)*v+i for i,v in enumerate(b)];x=[0]*n
        for rank,i in enumerate(sorted(range(n),key=values.__getitem__)):x[i]=rank
        assert all(x[i]<x[i+g] for g in (p,h) for i in range(n-g))
        W=q_inversions(x,q);assert W==q*L*L+L
        far=sum(x[i]>x[j] for i in range(n) for j in range(i+3*q,n,q))
        assert far==q*(L-1)**2+(L-1) and W-far==2*q*L-(q-1)
        rows.append(dict(L=L,N=n,shifts=W,far_shifts=far,short_shifts=W-far,
                         shifts_per_N=W/n))
    audit=dict(parameters=dict(d=d,q=q,p=p,h=h),rows=rows,
               all_checks_passed=True,exact_formula='N=75L; W=25L^2+L',
               scope='Arbitrary p/h sorted inputs only; no complete-word claim.')
    M,r=16400,128;d=8;q=M-7;p=M+1;h=M-5
    assert M%d==0 and p%3==h%3==0 and q%3==1
    assert M>=16*r*d and p-q<=2*M/r and 3*q-h>=2*(p-q)
    audit['fitting_parameters']=dict(M=M,r=r,d=d,q=q,p=p,h=h,
        exact_formula='N=3qL; W=qL^2+L',verified_modular_and_fitting_conditions=True)
    Path('scratch-agent-retained-gcd-log-obstruction-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
