"""Independent full-prefix sawtooth admission, finite fees and envelope audit.

No candidate, discovery, affine kernel or old verifier imported. General
all-N statements follow from the analytic arithmetic in the proof note.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import random


def construct(n):
    H=(n-1).bit_length();K=1
    while 1<<K<H+2:K+=1
    R=(H+K-1)//K;rng=random.Random(332061+n*1000003)
    gaps={1};anchors={1};samples=[]
    for j in range(H):
        scale=1<<(H-j)
        for q in [scale,scale-1]:
            if 0<q<n:gaps.add(q);anchors.add(q)
        if j%K:continue
        width=scale//2;count=min(R,width)
        for t in range(count):
            q=rng.randrange(width+t*width//count,width+(t+1)*width//count)
            if q<n:gaps.add(q);samples.append((q,j))
    return sorted(gaps,reverse=True),anchors,samples,H,K,R


def raw(n,m,d):
    A=2*m-d
    return [i+A*(2*(i%d)-(d-1))//2 for i in range(n)]


def literal(a,q):
    b=a[:];w=c=0
    for i in range(q,len(a)):
        key=b[i];j=i
        while j>=q:
            c+=1
            if b[j-q]<key:break
            b[j]=b[j-q];j-=q;w+=1
        b[j]=key
    return b,w,c


def exact_fee(n,m,d):
    T,r=divmod(n,d)
    return T*d*(d-1)//2-(m//d)*(d*(d*d-1)//6)+r*(d-1)-r*(r-1)//2


def direct_roots(n,m,d):
    q=m-1
    return sum(max(0,1+(n-1-k*q-a)//d) for a in range(d) for k in range(1,a+1))


def main():
    root=Path(__file__).resolve().parent
    admission=roots=stages=literal_histories=literal_passes=literal_moves=literal_comparisons=0
    inversion_pairs=prefix_coordinates=arith=0;large_rows=[]
    for H in [64,65,127,128,129,255,256,257,511,512,1024]:
        for n in [1<<H,(1<<(H-1))+1]:
            word,anchors,samples,actual_H,K,R=construct(n)
            assert H==actual_H
            d=1<<(K-3);sources=[];sum_lower=0
            assert d>=16 and n>=4*d
            for j in range(K,H//2+1,K):
                m=1<<(H-j);q=m-1;A=2*m-d;cut=word.index(q);old=word[:cut]
                assert m%d==0 and m>=d and m in old
                assert m*d<n//4+1
                threshold=(1<<(K-1))*m
                span=A*(d-1)
                assert span<2*m*d<threshold
                for g in old:
                    if g in anchors:
                        if g%d==0:
                            assert g>=m
                        else:
                            assert g%d==d-1 and g>=2*m-1 and g-A>=d-1
                    else:
                        assert g>=threshold and g>span
                    admission+=1
                for g,l in samples:
                    if g>q:
                        assert l<=j-K and g>=threshold
                formula=exact_fee(n,m,d)
                enumerated=direct_roots(n,m,d)
                assert enumerated==formula
                assert n-(d-1)*q>=F(3*n,4)
                assert (n-(d-1)*q)//d>=F(n,2*d)
                assert formula>=F(n*(d-1),4)>=F(n*d,8)>=F(n*H,64)
                roots+=d*(d-1)//2;stages+=1;sum_lower+=formula
                sources.append(dict(j=j,m=str(m),q=str(q),d=d,oldPasses=cut,
                                    exactFiniteStageMoves=str(formula),stageMovesPerN=str(F(formula,n))))
            J=H//(2*K);scan=sum(n-q for q in word)
            assert len(sources)==J and J>=F(H,4*K)
            assert scan<=6*F(n*H*H,K*K)
            envelope_lower=F(n*H*H,256*K)
            assert sum_lower>=envelope_lower and envelope_lower/scan>=F(K,1536)
            large_rows.append(dict(H=H,n=str(n),K=K,d=d,selectedStages=J,
                                   summedIndependentWitnessFees=str(sum_lower),
                                   exactWitnessEnvelopeToScans=str(F(sum_lower,scan)),
                                   universalEnvelopeToScansLower=str(F(K,1536)),sources=sources))
    # All-H arithmetic and source-length constraints, without constructing N!
    for H in range(64,20001):
        K=(H+1).bit_length()
        assert H>=K*K and H>=4*K and H//(2*K)>=F(H,4*K)
        assert H//2>=K-3
        assert 2*H+((H+K-1)//K)**2+1<=6*F(H*H,K*K)
        arith+=1
    # Literal one-pass formula plus complete synthetic old words at moderate
    # independent parameters, covering nonaligned N and all physical boundaries.
    rng=random.Random(20261014344)
    for d in [2,4,8,16,32]:
        for ratio in [1,2,4]:
            m=d*ratio;A=2*m-d
            for n in [8*m*d,8*m*d+1,8*m*d+d-1]:
                x=raw(n,m,d)
                assert len(set(x))==n
                # The exact old-gap structure used by the allN theorem:
                # m plus larger dyadic/m-minus-one anchors and arbitrary
                # far connectors greater than 2md, sorted in descending order.
                old={m}
                scale=2*m
                while scale<n:
                    old.update([scale,scale-1]);scale*=2
                lo=2*m*d
                for _ in range(8):
                    if lo<n:old.add(rng.randrange(lo,n))
                old=sorted(old,reverse=True)
                a=x[:]
                for g in old:
                    assert g>m-1 and all(a[i]<a[i+g] for i in range(n-g))
                    b,w,c=literal(a,g)
                    assert w==0 and b==a
                    prefix_coordinates+=n-g;literal_passes+=1;literal_comparisons+=c
                q=m-1
                # Independent finite q-chain pair enumeration for small cases.
                if n<=2048:
                    actual=sum(x[i]>x[j] for i in range(n) for j in range(i+q,n,q))
                    assert actual==exact_fee(n,m,d)
                    inversion_pairs+=sum(len(range(i+q,n,q)) for i in range(n))
                y,w,c=literal(a,q)
                assert w==exact_fee(n,m,d)==direct_roots(n,m,d)
                assert all(y[i]<y[i+q] for i in range(n-q))
                assert all(y[i]<y[i+g] for g in old for i in range(n-g))
                # Order-preserving finite rank compression must have identical
                # actual insertion move/comparison counts, including boundaries.
                rank={value:r for r,value in enumerate(sorted(x))}
                z=[rank[value] for value in x]
                yz,wz,cz=literal(z,q)
                assert (wz,cz)==(w,c) and yz==[rank[value] for value in y]
                literal_histories+=1;literal_passes+=2;literal_moves+=2*w;literal_comparisons+=2*c
    # Check the exact claimed complete inversion lag list using physical keys,
    # including many k>=d and every wrap, not just formula-to-formula equality.
    lag_checks=0
    for d in [2,4,8,16,32,64]:
        for ratio in [1,2,4,16]:
            m=d*ratio;A=2*m-d;q=m-1
            v=[A*(2*a-(d-1))//2 for a in range(d)]
            for a in range(d):
                for k in range(1,4*d+1):
                    positive=v[a]-v[(a-k)%d]-k*q>0
                    assert positive==(1<=k<=a)
                    lag_checks+=1
    audit=dict(scope='Uniform exact conditional-stage envelope obstruction, not summed actual whole-word cost.',
               actualCandidateSchedules=len(large_rows),selectedActualStages=stages,
               allOldGapAdmissionCoordinates=admission,finiteRootCounts=roots,
               allHArithmeticChecks=arith,literalOldPrefixHistories=literal_histories,
               literalPasses=literal_passes,literalMoves=literal_moves,literalKeyComparisons=literal_comparisons,
               literalPrefixOrderCoordinates=prefix_coordinates,independentFiniteInversionPairs=inversion_pairs,
               completeWrapLagChecks=lag_checks,rows=large_rows,
               universalStageLower='N*H/64',universalEnvelopeLower='N*H^2/(256*K)',
               universalEnvelopeToScansLower='K/1536')
    (root/'scratch-root-burst-exact-stage-envelope-barrier-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
