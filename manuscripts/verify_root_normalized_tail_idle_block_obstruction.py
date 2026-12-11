"""Independent finite-array and actual-prefix audit of failed T/m gate.

No constructor, affine kernel, discovery lab, or old verifier imports.
Writes its own audit; do not rerun after registration freezes it.
"""
from pathlib import Path
from fractions import Fraction
import json
import random
import sympy as sp


def actual_word(H):
    N=1<<H;K=1
    while (K+1)*2**(K+1)<=H:K+=1
    R=(H+K-1)//K;rng=random.Random(345061+N*1000003);gaps={1}
    for j in range(H):
        m=1<<(H-j)
        gaps.update(g for g in (m,m-1) if g<N)
        if j%K==0:
            width=m//2;count=min(R,width)
            for a in range(count):
                lo=width+a*width//count;hi=width+(a+1)*width//count
                q=rng.randrange(lo,hi)
                if q<N:gaps.add(q)
    return sorted(gaps,reverse=True),K


def inversion_count(values):
    ranks={v:j+1 for j,v in enumerate(sorted(values))};bit=[0]*(len(values)+1);I=seen=0
    for key in values:
        r=ranks[key];p=r;less=0
        while p:less+=bit[p];p-=p&-p
        I+=seen-less;p=r
        while p<len(bit):bit[p]+=1;p+=p&-p
        seen+=1
    return I


def insertion(values,q,check_drops=False):
    a=list(values);w=c=0
    for i in range(q,len(a)):
        key=a[i];j=i
        while j>=q:
            c+=1
            if a[j-q]<key:break
            if check_drops:
                assert q==2
                middle=a[j-1]
                drop=1+2*int(key<middle<a[j-q])
                assert drop in [1,3]
            a[j]=a[j-q];j-=q;w+=1
        a[j]=key
    return a,w,c


def closed_I(m,d):
    return m*(d-1)*(15*d*m-23*d+15*m+1)//6


def scaled_prefix(m,d,rng):
    N=8*d*m;K=(8*d).bit_length()-1;H=N.bit_length()-1;R=max(1,(H+K-1)//K)
    # Same spacing architecture, arbitrary independent choices; actual
    # balanced parameter checks are separately performed at large H.
    gaps=set()
    for j in range(K+1):
        scale=1<<(H-j)
        gaps.update(g for g in [scale,scale-1] if m<=g<N)
        if j%K==0:
            width=scale//2;count=min(R,width)
            for a in range(count):
                lo=width+a*width//count;hi=width+(a+1)*width//count
                g=rng.randrange(lo,hi)
                if m<=g<N:gaps.add(g)
    return sorted(gaps,reverse=True)


def main():
    m,d,u=sp.symbols('m d u',positive=True,integer=True)
    ell=2*m*u/d-1
    summed=sp.summation((d-u)*(8*m*ell-ell*(ell+1)/2),(u,1,d-1))
    formula=m*(d-1)*(15*d*m-23*d+15*m+1)/6
    assert sp.simplify(summed-formula)==0
    assert sp.expand(formula-2*m*m*(d*d-1)-m*(d-1)*(d*(3*m-23)+3*m+1)/6)==0
    large=[];prefixTests=coords=0
    for Kexpected in range(4,10):
        H=Kexpected*(1<<Kexpected);N=1<<H;word,K=actual_word(H)
        assert K==Kexpected
        d=1<<(K-3);m=N//(1<<K);A=2*m-2
        assert m>=8 and m%d==0 and N==8*d*m
        prefix=[g for g in word if g>=m]
        assert [g for g in word if m<=g<2*m]==[2*m-1,m]
        for g in prefix:
            for r in range(d):
                minimum=g+A*(((r+g)%d)-r)
                assert minimum>0
                coords+=1
            prefixTests+=1
        I=closed_I(m,d)
        # Independent O(d) direct residue/row-pair count at enormous N.
        direct=0
        for u in range(1,d):
            ell=((A+1)*u-1)//d
            assert ell==2*m*u//d-1 and 0<=ell<N//d
            direct+=(d-u)*((N//d)*ell-ell*(ell+1)//2)
        assert direct==I and I>=2*m*m*(d*d-1)
        lower=Fraction(I,12*N*m)
        assert lower>=Fraction(d,64)
        large.append(dict(H=H,K=K,d=d,prefixPasses=len(prefix),
                          lowerGateRatio=str(lower),universalLower=str(Fraction(d,64))))
    rng=random.Random(367061);small=[];literalPasses=positions=moves=comparisons=0
    for d in [2,4,8,16]:
        for multiple in [2,4,8]:
            m=max(8,multiple*d);N=8*d*m;A=2*m-2
            x=[i+A*(2*(i%d)-(d-1))//2 for i in range(N)]
            assert len(set(x))==N
            rank={v:j for j,v in enumerate(sorted(x))};ordinary=[rank[v] for v in x]
            I=inversion_count(ordinary);assert I==closed_I(m,d)
            prefix=scaled_prefix(m,d,rng)
            assert [g for g in prefix if m<=g<2*m]==[2*m-1,m]
            current=ordinary[:];C=0
            for q in prefix:
                out,w,c=insertion(current,q)
                assert w==0 and c==N-q and out==ordinary
                current=out;C+=c;literalPasses+=1;positions+=N
            z,R,C2=insertion(ordinary,2,True);y,S,C1=insertion(z,1)
            assert y==list(range(N))
            assert R==inversion_count(ordinary[::2])+inversion_count(ordinary[1::2])
            assert S==inversion_count(z) and I<=3*(R+S) and R+S<=I
            ratio=Fraction(R+S,4*N*m)
            assert ratio>=Fraction(d,64)
            moves+=R+S;comparisons+=C+C2+C1;literalPasses+=2;positions+=2*N
            small.append(dict(N=N,m=m,d=d,prefixPasses=len(prefix),
                              ordinaryInversions=I,tailMoves=R+S,exactGateRatio=str(ratio)))
    audit=dict(scope='Actual balanced prefix-fixed idle block rejects the proposed dyadic T/m constant-price gate. Constructor NOT rejected.',
               leanVerified=False,symbolicFiniteInversionIdentity=True,
               symbolicReserveLowerIdentity=True,actualBalancedCases=len(large),
               actualPrefixGapTests=prefixTests,actualPrefixResidueCoordinates=coords,
               scaledFiniteCases=len(small),literalPasses=literalPasses,
               literalCheckpointPositions=positions,literalMoves=moves,
               literalComparisons=comparisons,actualBalanced=large,scaledFinite=small)
    Path('scratch-root-normalized-tail-idle-block-obstruction-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key not in ['actualBalanced','scaledFinite']},ensure_ascii=False))
    print(json.dumps([dict(K=r['K'],d=r['d'],lower=float(Fraction(r['lowerGateRatio']))) for r in large]))


if __name__=='__main__':main()
