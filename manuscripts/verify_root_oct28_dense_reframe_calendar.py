"""Exact signed expansion and DC global calendar; no enormous arrays executed."""
from math import comb
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def ceildiv(a,b): return (a+b-1)//b


def expansion(B,rho,K,A,k):
    terms=[]
    # (B-1)^(A-k) * [-B^(K+1)+(rho+1)B-rho]^k
    for j in range(A-k+1):
        outer=comb(A-k,j)*(-1)**(A-k-j)
        for a in range(k+1):
            for b in range(k-a+1):
                c=k-a-b
                coef=outer*comb(k,a)*comb(k-a,b)*(-1)**a*(rho+1)**b*(-rho)**c
                terms.append((coef,j+a*(K+1)+b))
    return terms


def local():
    cases=digits=reductions=0
    for B in [4,8,16,64]:
        for rho in [1,B//2-1,B-1]:
            for K in [1,2,7,31]:
                lam=rho-sum(B**a for a in range(1,K+1))
                Z=-B**(K+1)+(rho+1)*B-rho
                assert (B-1)*lam==Z
                for A in [2,4,8]:
                    bound=(A+1)*comb(A+2,2)*(4*A+1)
                    for k in range(1,A+1):
                        terms=expansion(B,rho,K,A,k)
                        expected=(B-1)**A*lam**k
                        assert sum(coef*B**ell for coef,ell in terms)==expected
                        assert len(terms)<=(A+1)*comb(A+2,2)
                        signed=[]
                        for coef,ell in terms:
                            assert abs(coef)<=6**A*B**A
                            v=abs(coef); count=0; sign=1 if coef>0 else -1
                            while v:
                                v,digit=divmod(v,B)
                                if digit: signed.append((sign,digit,ell+count))
                                count+=1
                            assert count<=4*A+1
                        assert len(signed)<=bound
                        digits+=len(signed)
                        for h in [3,7,13]:
                            H=1<<h
                            for shift in [0,1,4]:
                                assert sum(s*b*pow(B,ell+shift,H) for s,b,ell in signed)%H==expected*pow(B,shift,H)%H
                                reductions+=1
                        cases+=1
    return dict(exact_expansions=cases,signed_digit_terms=digits,partial_top_modular_checks=reductions)


def calendar(u):
    A=200;C=(A+1)*comb(A+2,2)*(4*A+1)
    h=1<<u;t=u//4;q=u//100;r=u//20
    B=1<<t;R=1<<q;rho=(1<<r)-1;K=rho//8
    M=1<<((R//(64*C)).bit_length()-1)
    assert M>=4 and B%M==0 and M<=h
    assert M*64*C<=R<M*128*C
    assert 2*R+2*K<=rho and rho<B
    assert pow(B-1,A,M)==1
    assert 8*M*C<=R//8
    assert 8*h*M<=R**(A+1)  # deep error <= G/2 uniformly m<=h
    first=h-q*ceildiv(h,2*q)
    stride=ceildiv(8*u,q);step=stride*q
    count=(first-ceildiv(h,4))//step+1
    mmin=ceildiv(ceildiv(h,4),t)
    assert h//2-1>=8*u
    assert 8*u<=step<8*u+q
    assert 140*count<=h**5
    inv=(M-2)*(M-3)//2
    assert 16*inv>=M*M
    coeff=Fraction(count*(mmin-1)*inv*u*u,2*M*R*h*h)
    assert coeff>=Fraction(1,(1<<22)*C)
    return dict(log2_h0=u,log2_R=q,log2_M=M.bit_length()-1,
                clearing_depth=A,signed_term_bound=C,calendar_stride=step,
                level_count_bitlength=count.bit_length(),
                normalized_lower_coefficient=float(coeff))


def variable_depth(u):
    h=1<<u;A=2*u;C=(A+1)*comb(A+2,2)*(4*A+1)
    t=u//4;B=1<<t
    assert C<=1024*u**4 and (1<<A)>=h*h
    # Exact smallest dyadic jump satisfying the GI9 good-bin guarantee.
    q=(u**31-1).bit_length();R=1<<q
    assert R>=u**31 and R<B//2
    M=1<<((R//(64*C)).bit_length()-1)
    assert M>=4 and B%M==0 and M<=h
    assert 8*M*C<=R//8
    assert 8*h*M<=R*(1<<A)
    assert M*131072>=u**27
    # At every later depth, physical growth >=2 multiplies the guard.
    for k in [A+1,A+2,A+17,2*A]:
        assert 8*h*M<=R*(1<<(k-1))
    # Conservative original-bin count and full-digit counts, after
    # discarding bad bins, choosing a parity, and retaining half mass.
    levels=h//(1024*u);digits=h//(8*t)
    assert levels>0 and digits>1
    assert 140*levels<=h**5
    coefficient=Fraction(levels*(digits-1)*M,32)
    joint_target=Fraction(h*h,t*(u.bit_length()-1))
    assert coefficient>=joint_target
    return dict(log2_h0=u,clearing_depth=A,signed_term_bound=C,
                selected_min_log2_R=q,selected_log2_M=M.bit_length()-1,
                deep_history_depths_checked=4,
                variable_ratio_sparse_branch_exceeds_joint_target=True)


def multiply_poly(left,right):
    out={}
    for a,c in left.items():
        for b,d in right.items():out[a+b]=out.get(a+b,0)+c*d
    return {a:c for a,c in out.items() if c}


def compositions(n,s):
    if s==1:
        yield (n,);return
    for a in range(n+1):
        for tail in compositions(n-a,s-1):yield (a,)+tail


def multinomial_terms(poly,power):
    items=list(poly.items())
    for counts in compositions(power,len(items)):
        coefficient=1;degree=0;left=power
        for (ell,c),count in zip(items,counts):
            coefficient*=comb(left,count)*c**count;left-=count;degree+=ell*count
        yield coefficient,degree


def rational():
    cases=terms_checked=0
    for B in [16,32,64]:
        for Q in [{0:1},{0:-1,1:1},{0:3,2:1}]:
            for lam in [{0:3,1:-1,5:-1},{0:7,2:-1,3:-1,4:-1},{0:1,11:-1}]:
                P=multiply_poly(Q,lam);p=len(P);q=len(Q);e=2
                if B<p*q:continue
                evaluate=lambda f:sum(c*B**a for a,c in f.items())
                assert evaluate(Q)%2 and evaluate(lam)%2
                assert evaluate(P)==evaluate(Q)*evaluate(lam)
                assert max(abs(c) for c in [*P.values(),*Q.values()])<=B**e
                for A in [2,4]:
                    for k in range(1,A+1):
                        raw=[(a*b,j+l) for (a,j),(b,l) in product(multinomial_terms(Q,A-k),multinomial_terms(P,k))]
                        assert len(raw)<=(A+1)**(p+q-2)
                        expected=evaluate(Q)**A*evaluate(lam)**k
                        assert sum(c*B**j for c,j in raw)==expected
                        digits=0
                        for c,j in raw:
                            assert abs(c)<=B**((e+1)*A)
                            count=0;v=abs(c)
                            while v:
                                v,b=divmod(v,B);count+=1;digits+=bool(b)
                            assert count<=(e+1)*A+1
                        assert digits<=((e+1)*A+1)*(A+1)**(p+q-2)
                        terms_checked+=len(raw);cases+=1
    return dict(exact_sparse_rational_expansions=cases,raw_monomial_terms=terms_checked)


def alphabet():
    checks=0
    Qs=[{0:-1,1:1},{0:1,2:1}]
    lambdas=[{0:3,1:-1},{0:5,3:-1}]
    Ps=[multiply_poly(Q,L) for Q,L in zip(Qs,lambdas)]
    for B in [16,32,64]:
        val=lambda poly:sum(c*B**j for j,c in poly.items())
        qs=list(map(val,Qs));ls=list(map(val,lambdas));ps=list(map(val,Ps))
        for A in [2,4,8]:
            D=qs[0]**A*qs[1]**A
            for k in range(1,A+1):
                for word in product(range(2),repeat=k):
                    alpha=1
                    for typ in word:alpha*=ls[typ]
                    ks=[word.count(typ) for typ in range(2)]
                    cleared=1
                    for typ in range(2):cleared*=qs[typ]**(A-ks[typ])*ps[typ]**ks[typ]
                    assert D*alpha==cleared
                    # Extend units to successively larger true old
                    # physical moduli, then compare at current H.
                    H=1<<13;anchor=H;oldc=3
                    for index,typ in enumerate(reversed(word)):
                        anchor*=2 if index%2 else 8
                        oldc=oldc*ls[typ]%anchor
                    # Reducing early loses high bits at larger moduli,
                    # but the current-H congruence is the exact invariant.
                    assert D*oldc%H==3*cleared%H
                    checks+=1
    return dict(bounded_alphabet_chronologies=checks,alphabet_size=2)


def main():
    result=dict(scope='Exact DC signed expansions and global calendar/deep-history/mass bounds; symbolic giant parameters, no literal giant arrays',
                local=local(),calendar=[calendar(u) for u in [4096,4200,4400,4800,6000,8000,10000,12000]],
                variable_depth=[variable_depth(u) for u in [4096,6000,8000,12000]],rational=rational(),alphabet=alphabet(),failures=0)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':main()
