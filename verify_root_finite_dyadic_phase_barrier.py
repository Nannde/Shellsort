"""Independent extremal one-sided cone certificate and actual prefix ideals.
Large cases check all generators and explicit Green rectangles by integers/
Fractions; small physical cases compute exact semigroup then rank-refine it.
No imports of frozen verifiers.
"""
from fractions import Fraction
from pathlib import Path
from math import ceil
import json


def constants(alphabet):
    alphabet=set(alphabet)|{(1,0)}
    C=max(c for c,s in alphabet);A=max(1,max(abs(s) for c,s in alphabet))
    negative=max((-s for c,s in alphabet if s<0),default=0)
    if negative:
        sigma=-1;S=negative;c0=min(c for c,s in alphabet if s==-S)
    else:
        sigma=1;S=max(s for c,s in alphabet)
        assert S>0
        c0=min(c for c,s in alphabet if s==S)
    L=(2*C-1).bit_length();T0=c0*(1<<L)
    kappa=max(Fraction(S,T0+1),Fraction(S-1,T0))
    delta=S-kappa*T0
    J=ceil(8*S/delta)+2
    D=64*A*T0*(J+3)
    return alphabet,A,C,sigma,S,c0,L,T0,kappa,delta,J,D


def backbone(n,alphabet):
    gaps=set()
    for c,s in alphabet:
        a=0
        while c*(1<<a)+s<n:
            g=c*(1<<a)+s
            if g>0:gaps.add(g)
            a+=1
    return gaps


def insert(x,q):
    y=list(x);W=0
    for i in range(q,len(y)):
        key=y[i];j=i
        while j>=q and y[j-q]>key:
            y[j]=y[j-q];j-=q;W+=1
        y[j]=key
    return y,W


def semigroup(B,gens):
    # Binary coefficient decomposition computes exact unbounded closure.
    mask=(1<<B)-1;bits=1
    for g in sorted(set(gens)):
        shift=g
        while shift<B:
            bits=(bits|(bits<<shift))&mask
            shift*=2
    return {i for i in range(B) if (bits>>i)&1}


def main():
    alphabets=[[(1,0),(1,-1)],[(1,0),(1,1)],
               [(1,0),(1,-1),(3,-1),(1,1)],
               [(1,0),(3,2),(5,-3),(1,-2)],
               [(1,0),(7,-1),(11,1)],[(1,0),(3,-7),(5,4)]]
    all_generators=rectangles=holes=source_unique=0;large_rows=[]
    for original in alphabets:
        alpha,A,C,sigma,S,c0,L,T0,kappa,delta,J,D=constants(original)
        for multiplier in (2,8,32):
            threshold=max(multiplier*D,128*A*T0,4*A+4)
            R=1<<((threshold-1).bit_length())
            B=R*R//(16*A);target=T0*R+sigma*S
            n=R//D
            assert n>=2 and B>4*T0*R+A
            prefix=[g for g in backbone(2*B,alpha) if target<g<B]
            for g in prefix:
                T,e=divmod(g,R)
                if e>R//2:T+=1;e-=R
                assert T>=T0 and abs(e)<=A
                assert sigma*e<=kappa*T
                all_generators+=1
            p=2*T0*R+sigma*S;q=4*T0*R+sigma*S
            assert p in prefix and q in prefix
            sample=sorted({0,1,n//2,n})
            points={u*p+v*q for u in sample for v in sample}
            assert len(points)==len(sample)**2
            source_unique+=1
            for u in sample:
                for v in sample:
                    s=u*p+v*q
                    for j in (J*n,J*n+1,(3*J*n)//2,2*J*n):
                        T=2*T0*u+4*T0*v+T0*j
                        e=sigma*S*(u+v+j)
                        value=s+j*target
                        assert value==R*T+e and 0<=s<value<B
                        assert abs(e)<R/8
                        assert sigma*e>kappa*T
                        holes+=1
            assert (n+1)**2*(J*n+1)>=R**3//(8*D**3)
            rectangles+=1
            large_rows.append(dict(alphabet=sorted(alpha),R=R,block=B,target=target,
                                   S=S,T0=T0,kappa=str(kappa),delta=str(delta),
                                   J=J,D=D,dense_source_parameter=n))
    physical_rows=[];full_word_rows=[]
    for original in alphabets[:3]:
        alpha,A,C,sigma,S,c0,L,T0,kappa,delta,J,D=constants(original)
        for R in (128,256,512):
            B=R*R//(16*A);target=T0*R+sigma*S
            if target>=B:continue
            prefix=sorted((g for g in backbone(B,alpha) if g>target),reverse=True)
            closed=semigroup(B,prefix)
            holeset=set(range(B))-closed
            low=sorted(holeset);high=sorted(closed)
            x=[None]*B
            for rank,p in enumerate(low+high):x[p]=rank
            for g in prefix:
                assert all(x[i]<x[i+g] for i in range(B-g))
                y,W=insert(x,g)
                assert y==x and W==0
            gamma=sum(t not in closed for s in closed for t in range(s+target,B,target))
            y,W=insert(x,target)
            assert W==gamma and W>0
            physical_rows.append(dict(alphabet=sorted(alpha),R=R,block=B,target=target,
                                      exact_semigroup_size=len(closed),prefix_passes=len(prefix),
                                      actual_target_moves=W,actual_prefix_moves=0))
            if R==256:
                N=4*B+3;b=2*B+1
                allgaps=backbone(N,alpha)
                base=1
                while base<N:
                    g=base
                    while g<N:allgaps.add(g);g*=2
                    base*=b
                big=[copy*B+v for copy in range(4) for v in x]+list(range(4*B,N))
                current=big[:];checked=0
                for g in sorted(allgaps,reverse=True):
                    if g<=target:break
                    current,w=insert(current,g)
                    assert current==big and w==0
                    checked+=1
                current,w=insert(current,target)
                assert w==4*gamma
                full_word_rows.append(dict(N=N,radix=b,alphabet=sorted(alpha),block=B,
                                           target=target,all_earlier_grid_dictionary_passes=checked,
                                           actual_prefix_moves=0,actual_target_moves=w))
    # Pure zero-offset alphabets: largest odd multiplier gives common old R gcd.
    gcd_rows=[]
    for Cset in ((1,),(1,3),(1,3,5),(1,3,7,11)):
        for R in (4,8,16,32):
            cmax=max(Cset);target=cmax*R//2;B=cmax*R*R
            prefix=[g for g in backbone(B,[(c,0) for c in Cset]) if g>target]
            assert all(g%R==0 for g in prefix)
            # Reverse the order of two old R/2 residue-rank bands.
            positions=sorted(range(B),key=lambda i:(i%R<R//2,i%R,i//R))
            x=[None]*B
            for rank,p in enumerate(positions):x[p]=rank
            assert all(x[i]<x[i+R] for i in range(B-R))
            y,W=insert(x,target)
            expected=B*R//4+R*R//4
            assert W==expected and W>=B*R//4
            gcd_rows.append(dict(odd_multipliers=Cset,R=R,block=B,target=target,
                                 actual_target_moves=W))
    result=dict(one_sided_cone_all_prefix_generator_checks=all_generators,
                explicit_green_rectangle_certificates=rectangles,
                exact_big_integer_source_uniqueness_checks=source_unique,
                sampled_translated_source_holes=holes,
                full_finite_semigroup_actual_prefix_cases=physical_rows,
                whole_N_grid_dictionary_prefix_cases=full_word_rows,
                pure_zero_offset_gcd_actual_cases=gcd_rows,
                all_parameter_certificate_rows=large_rows,passed=True,
                scope='Extremal fixed affine-dyadic phase alphabet has one-sided cone below a quadratic cutoff; exact dense-source/target-hole Green rectangle and actual semigroup rank refinement. Pure zero-offset ladders have a gcd witness. Gives broad full-radix-grid patch obstruction with explicit dictionary-parameter constants, not all schedules or a new universal lower.')
    Path('scratch-root-finite-dyadic-phase-barrier-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in (
        'full_finite_semigroup_actual_prefix_cases','whole_N_grid_dictionary_prefix_cases','pure_zero_offset_gcd_actual_cases',
        'all_parameter_certificate_rows')},ensure_ascii=False))


if __name__=='__main__':main()
