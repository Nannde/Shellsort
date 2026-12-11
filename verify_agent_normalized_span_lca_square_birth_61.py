"""Exact rational audit of the new kernel on retree's source family."""
from fractions import Fraction
import json
from pathlib import Path
from verify_agent_fixed_lag_weighted_contraction_61 import sort_gap

def source(M):
    q=M-3;n=3*q+1;x=[None]*M
    for i,v in zip((0,1,2,4,6,M-5,M-1),(0,1,5,4,2,6,3)):x[i]=v
    rank=7
    for i in range(M):
        if x[i] is None:x[i]=rank;rank+=1
    x.extend(range(M,n));return x

def kernel(a,b):return Fraction(a-b,(1<<(a^b).bit_length())**2)
def incident_drop(x,u,v,d,weight):
    a,b=x[u],x[v]
    def term(t,z,c,i):
        if (z-i)%d or (t-c)*(z-i)>=0:return 0
        return weight(max(t,c),min(t,c))
    return sum(term(a,u,c,i)+term(b,v,c,i)-term(a,v,c,i)-term(b,u,c,i)
               for i,c in enumerate(x) if i not in (u,v))

def main():
    rows=[]
    for M in (16,32,64,128,8192):
        d=4;p,h,q=M+1,M-1,M-3;x=source(M);n=len(x)
        assert all(x[i]<x[i+g] for g in (p,h) for i in range(n-g))
        assert p%d==q%d==1 and h%d==3 and 3*q-h>=2*(p-q)
        y=sort_gap(x,q);expected=x[:];expected[2],expected[M-1]=expected[M-1],expected[2]
        assert y==expected
        delta=incident_drop(x,2,M-1,d,kernel)
        exact=-Fraction(1,4)-Fraction(1,4*M)-Fraction(2,M*M)
        assert delta==exact and delta<-Fraction(1,4)
        linear=incident_drop(x,2,M-1,d,lambda a,b:a-b)
        counts=incident_drop(x,2,M-1,d,lambda a,b:1)
        assert linear==M//2 and counts==0
        row=dict(M=M,N=n,d=d,p=p,h=h,q=q,actual_shifts=1,
                 normalized_span_drop=str(delta),linear_span_drop=linear,Id_drop=counts)
        if M>=8192:
            r=128;assert M>=16*r*d and (p-q)*r<=2*M;row['high_fit_r']=r
        rows.append(row)
    audit=dict(all_checks_passed=True,rows=rows,
        exact_formula='Delta Phi = -1/4 -1/(4M) -2/M^2 for dyadic M>=16',
        source_credit='scratch-agent-rank-normalized-retained-fine-birth-61.md',
        kernel='(rank_high-rank_low)/LCA_size^2',
        scope='Monotonicity obstruction only; one short swap; no controlled-birth or full-prefix no-go.')
    Path('scratch-agent-normalized-span-lca-square-birth-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
