"""Independent general-residue triangle fold, selector continuity, and gap-three audit."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import random
from verify_agent_affine_closed_cost_61 import cycles_fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source
from verify_agent_affine_trimmed_core_61 import rank_periodic


def fold_with_ties(v,q):
    """Conserved-sum periodic fold for real keys; equal values are permitted."""
    d=len(v)
    assert gcd(q,d)==1
    order=[j*q%d for j in range(d)]
    P=d*q
    y=[v[a]+q*j for j,a in enumerate(order)]
    residues=sorted(z%P for z in y)
    shift=(sum(y)-sum(residues))/P
    assert shift.denominator==1
    c,h=divmod(shift.numerator,d)
    z=[x+c*P for x in residues[h:]]+[x+(c+1)*P for x in residues[:h]]
    out=[None]*d
    for j,a in enumerate(order):out[a]=z[j]-q*j
    assert sum(out)==sum(v)
    return out


def triangle(d,q):
    return [q*(F(min(a,d-1-a))-F(d-2,4)) for a in range(d)]


def energy(v):return sum(x*x for x in v)


def finite_fold(v,q,n):
    raw=[F(i)+v[i%len(v)] for i in range(n)]
    out=raw[:]
    for a in range(q):
        positions=list(range(a,n,q))
        for i,x in zip(positions,sorted(raw[i] for i in positions)):out[i]=x
    return out


def check_cone(v,q):
    d=len(v)
    ideal=triangle(d,q)
    rho=max(abs(x-y) for x,y in zip(v,ideal))
    assert rho<=F(q*d,128)
    reference=fold_with_ties(ideal,q)
    out=cycles_fold(v,q)
    assert max(abs(x-y) for x,y in zip(out,reference))<=rho
    s=q%d
    g=max(gcd(s-1,d),gcd(s+1,d))
    assert energy(reference)==F(q*q*d*(g*g-4),48)
    assert energy(out)*(15*d)**2<=energy(v)*(16*g+d)**2
    if s not in [1,d-1]:assert 25*energy(out)<=9*energy(v)
    if g<=d//4:assert 9*energy(out)<=energy(v)
    if g==4 and d>=64:assert 225*energy(out)<=4*energy(v)


def asymmetric(d,M,L):
    P=d-L
    B=M-2*d
    total=B*L
    C=d//2-1
    a=(C+d-L)//2
    real=[None]*d
    value=F(total,2)
    real[a%d]=value
    for j in range(L):
        value-=B
        real[(a+j+1)%d]=value
    for j in range(P-1):
        value+=F(total,P)
        real[(a+L+j+1)%d]=value
    return rank_periodic(real)


def gap_three(v,q,P,H):
    d=len(v)
    assert q%d==3 and P%d==1 and H%d==d-1
    assert all(-P<=v[(a+1)%d]-v[a]<=H for a in range(d))
    w=cycles_fold(v,q)
    assert all(-P<=w[(a+1)%d]-w[a]<=H for a in range(d))
    z=[F(w[a]+w[(a+1)%d]+w[(a+2)%d],3) for a in range(d)]
    delta=[z[(a+1)%d]-z[a] for a in range(d)]
    assert all(-F(q,3)<=x<=H for x in delta)
    K=max(P,H)
    assert max(abs(x-y) for x,y in zip(w,z))<=K
    integral=energy(z)-sum(x*x for x in delta)/6
    continuum=F(d**3,12)*F(H*q,3*H+q)**2
    assert integral<=continuum
    # Exact Minkowski check without floating-point square roots.
    a,b,c=energy(w),energy(z),d*K*K
    if a>b+c:assert (a-b-c)**2<=4*b*c
    assert energy(z)<=continuum+F(d,6)*max(H,F(q,3))**2
    return F(energy(w),energy(v))


def main():
    rng=random.Random(2026101121)
    counts=dict(ideal_folds=0,integer_cone_folds=0,finite_selector_checks=0,
                asymmetric_gap_three=0,hidden_common_period=0)
    for d in [4,8,16,32,64,128,256]:
        for s in range(1,d,2):
            q=(1<<30)-d+s
            ideal=triangle(d,q)
            out=fold_with_ties(ideal,q)
            g=max(gcd(s-1,d),gcd(s+1,d))
            assert energy(ideal)==F(q*q*d*(d*d-4),48)
            assert energy(out)==F(q*q*d*(g*g-4),48)
            counts['ideal_folds']+=1
            check_cone(reflection_source(1<<30,d),q)
            counts['integer_cone_folds']+=1
        for trial in range(12):
            s=rng.choice(list(range(1,d,2)))
            q=(1<<30)-d+s
            real=triangle(d,q)
            C=d//2-1
            for a in range(d):
                b=(C-a)%d
                if a<b:
                    noise=F(rng.randrange(-q*d,q*d),512*1000003)
                    real[a]+=noise
                    real[b]-=noise
            v=rank_periodic(real)
            if v is None:continue
            check_cone(v,q)
            counts['integer_cone_folds']+=1
    for d in [4,8,16]:
        for s in range(1,d,2):
            q=2*d+s
            ideal=triangle(d,q)
            actual=reflection_source(4*d,d)
            V=max(max(map(abs,ideal)),max(map(abs,actual)))
            n=int(16*V+8*d*q)+1
            out_ideal=finite_fold(ideal,q,n)
            out_actual=finite_fold(actual,q,n)
            p_ideal=fold_with_ties(ideal,q)
            p_actual=cycles_fold(actual,q)
            rho=max(abs(x-y) for x,y in zip(ideal,actual))
            for i in range(n):
                assert abs(out_ideal[i]-out_actual[i])<=rho
                if 4*V<i<n-1-4*V:
                    assert out_ideal[i]-i==p_ideal[i%d]
                    assert out_actual[i]-i==p_actual[i%d]
            counts['finite_selector_checks']+=1
    asym=[]
    M=1<<128
    for d in [512,1024]:
        for fraction in [F(1,3),F(3,8),F(2,5),F(9,20),F(49,100)]:
            L=int(d*fraction)
            if L%2==0:L+=1
            v=asymmetric(d,M,L)
            if v is None:continue
            q=M-d+3
            P=M+8*d+1
            H=M-1
            ratio=gap_three(v,q,P,H)
            assert energy(v)>=F(M*M*d**3,128)
            assert max(P,H,q)<=F(17*M,16)
            assert 8*energy(cycles_fold(v,q))<=7*energy(v)
            asym.append(dict(d=d,falling_length=L,energy_ratio=float(ratio)))
            counts['asymmetric_gap_three']+=1
    hidden=[]
    for d in [32,64,128,256]:
        g=d//2
        base=reflection_source(M,g)
        v=base+base
        q=M-g+1
        assert q%d==g+1 and q%g==1
        out=cycles_fold(v,q)
        small=cycles_fold(base,q)
        assert out==small+small
        ratio=F(energy(out),energy(v))
        assert ratio>F(99,100)
        hidden.append(dict(advertised_d=d,true_period=g,residue=q%d,
                           energy_ratio=float(ratio),energy_ratio_exact=str(ratio)))
        counts['hidden_common_period']+=1
    result=dict(all_checks_passed=True,counts=counts,seed=2026101121,
                asymmetric_examples=asym,hidden_period_examples=hidden,
                scope='triangle-cone mixing contraction, conditional gap-three energy gate, and true-period obstruction; no all-input/full-word upper')
    Path('scratch-agent-affine-mixing-gate-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
