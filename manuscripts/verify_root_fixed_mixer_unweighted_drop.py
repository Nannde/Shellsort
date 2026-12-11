"""Independent exact cost, indicator-change and fixed-mixer checks."""
from pathlib import Path
import hashlib,json,math


def lex_ranks(N,g):
    counts=[(N-1-c)//g+1 if c<N else 0 for c in range(g)]
    prefix=[];total=0
    for count in counts:prefix.append(total);total+=count
    assert total==N
    return [prefix[i%g]+i//g for i in range(N)]


def complete_sort(x,q):
    y=x.copy();moves=0
    for root in range(min(q,len(x))):
        chain=x[root::q]
        moves+=sum(chain[i]>chain[j] for i in range(len(chain)) for j in range(i+1,len(chain)))
        y[root::q]=sorted(chain)
    return y,moves


def Id(x,d):
    # Independent Fenwick count on distinct ranks, residue chains interleaved.
    total=0;N=len(x)
    for r in range(d):
        bit=[0]*(N+1);seen=0
        for value in x[r::d]:
            k=value+1;le=0
            while k:le+=bit[k];k-=k&-k
            total+=seen-le;seen+=1;k=value+1
            while k<=N:bit[k]+=1;k+=k&-k
    return total


def ceildiv(a,b):return (a+b-1)//b


def check(g,K,R,full_id=False):
    q=K*g-2;N=q*R;B=2*(R-1)
    assert 2*R<g
    x=lex_ranks(N,g);y,W=complete_sort(x,q)
    assert 6*W==3*q*R*(R-1)-2*K*R*(R*R-1)
    assert all(y[i]<y[i+q] for i in range(N-q))
    # Recover exact old color from rank interval boundaries.
    oldcolors=[i%g for i in range(N)]
    colorof=[0]*N
    for i,value in enumerate(x):colorof[value]=oldcolors[i]
    newcolors=[colorof[value] for value in y]
    assert all(min((a-b)%g,(b-a)%g)<=B for a,b in zip(oldcolors,newcolors))
    H=2*B*ceildiv(N,g)*ceildiv(N,8)+N*(4*B+1)*ceildiv(N,8*g)
    out=dict(g=g,K=K,R=R,N=N,moves=W,indicator_change_bound=H)
    if full_id:
        before=Id(x,8);after=Id(y,8)
        assert abs(before-after)<=H
        out.update(Id_before=before,Id_after=after,Id_drop=before-after)
    return out


def order2(g):
    z=2%g;P=1
    while z!=1:z=2*z%g;P+=1;assert P<=g-1
    return P


def main():
    cost_cases=0;indicator_cases=0
    for g in range(11,76,8):
        for K in [1,5,9,13]:
            for R in range(2,min(9,g//2)+1):
                if 2*R>=g:continue
                check(g,K,R,True);cost_cases+=1;indicator_cases+=1
    # Actual exact aligned mixer, high fit and first central window.
    M=65536;g=19;R=7;r=128;h=M-5;Hmix=h//g
    t=ceildiv(M-28*r,32*r*g);ell=7+8*t*g;K=Hmix-8*t
    q=M-ell;p=(K+2)*g;a=3*q-h;delta=p-q
    assert h%g==0 and h==M-5
    assert p%8==q%8==1 and h%8==3
    assert M>=16*8*r and delta*r<=2*M and a>=2*delta
    assert M<=8*r*ell<=3*M and M//2<=q<p<M
    actual=check(g,K,R,True)
    x=lex_ranks(q*R,g)
    assert all(x[i]<x[i+p] for i in range(len(x)-p))
    assert all(x[i]<x[i+h] for i in range(len(x)-h))
    actual.update(M=M,r=r,h=h,p=p,q=q,ell=ell,a=a,delta=delta)
    symbolic=[]
    for m in range(4,17):
        g=2**m-5;P=order2(g);n=m+ceildiv(m*m-m,P)*P;M=1<<n
        assert m*m<=n<m*m+P<=m*m+g and pow(2,n,g)==5
        r=math.ceil(max(128,16*n*math.log(2)/math.log(n*math.log(2))))
        t=ceildiv(M-28*r,32*r*g);ell=7+8*t*g
        Hmix=(M-5)//g;K=Hmix-8*t;q=K*g-2;p=(K+2)*g;h=M-5
        R=m;N=q*R;B=2*(R-1);a=3*q-h;delta=p-q
        assert K>=5 and 2*R<g and h%g==0
        assert h%8==3 and p%8==q%8==1
        assert 8*r*ell>=M and 8*r*ell<=3*M
        assert M>=16*8*r and delta*r<=2*M and a>=2*delta
        assert M//2<=q<p<h<M
        budget=2*B*ceildiv(N,g)*ceildiv(N,8)+N*(4*B+1)*ceildiv(N,8*g)
        cost6=3*q*R*(R-1)-2*K*R*(R*R-1)
        symbolic.append(dict(m=m,g=g,order=P,n=n,r=r,log2_N=N.bit_length()-1,
            W_over_N=cost6/(6*N),scaled_absolute_drop_bound=8*budget/(a*N)))
    certificate=next(row for row in symbolic if row['m']==12)
    assert certificate['W_over_N']-3*certificate['scaled_absolute_drop_bound']>2.5
    note='scratch-root-fixed-mixer-unweighted-drop-counterfamily.md'
    result=dict(all_checks_passed=True,independent_exact_cost_cases=cost_cases,
        independent_Id_change_cases=indicator_cases,materialized_exact_mixer=actual,
        analytic_parameter_certificates=symbolic,proof=note,
        proof_hash=hashlib.sha256(Path(note).read_bytes()).hexdigest(),
        scope='Two retained gaps, exact h=M-5, dyadic central/high fit; no full older prefix or static inventory obstruction.')
    Path('scratch-root-fixed-mixer-unweighted-drop-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
