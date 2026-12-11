"""Independent actual complete-rectangle / inert-tail action-face audit.

No discovery or frozen verifier imports. Literal standard binary and
ordinary insertion, full-word actions, ALL quadratic feature moments,
signed subset selection and exact global class arithmetic. Writes448
audit only. Signed face contrasts are NOT a same-input cost witness.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations,combinations
from math import isqrt,comb
from pathlib import Path
from random import Random
import json

from scratch_root_complete_face_action_product import (
    complete_mirror_face,complete_face_weight_budget,
    complete_rectangle_face,inert_tail_face,signed_fixed_size_subset,
    global_linear_action_class_floor)

ROOT=Path(__file__).resolve().parent


def literal(values,word):
    a=list(values);W=C=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C


def ordinary_refinement(N,B,reverse_classes=False):
    a=[None]*N;k=0
    sites=tuple(reversed(range(N))) if reverse_classes else tuple(range(N))
    for i in sites:
        if B>>i&1:a[i]=k;k+=1
    for i in sites:
        if a[i] is None:a[i]=k;k+=1
    return tuple(a)


def ell(B,H,v):
    return sum((v[s]*(int(B>>s&1)+int(B>>(2*H-1-s)&1)-1) for s in range(H)),F(0))


def actual_face_action(H,B,word,expected,counts,*,numeric=False):
    binary=tuple(0 if B>>i&1 else 1 for i in range(2*H))
    out,W,C=literal(binary,word);assert W==expected
    assert C==H*(H+1)//2
    counts['literalFullBinaryRectangleOrInertTailWordActions']+=1
    if numeric:
        for reverse_classes in (False,True):
            x=ordinary_refinement(2*H,B,reverse_classes);y,w,c=literal(x,word);low=B.bit_count()
            projected=tuple(0 if key<low else 1 for key in y)
            assert projected==out
            assert c==C and w>=W
            counts['ordinaryFullInsertionThresholdProjectionChecks']+=1
            if w>W:counts['positiveWithinClassNumericBackgroundHistories']+=1


def contrast_features(N,terms):
    # Every feature coefficient is exact rational. Terms are already
    # weighted face probabilities; checking ALL monomials certifies
    # annihilation of ANY quadratic Q, not a sampled polynomial.
    features={():F(0)}
    features.update({(i,):F(0) for i in range(N)})
    features.update({(i,j):F(0) for i,j in combinations(range(N),2)})
    for B,w in terms:
        features[()]+=w
        sites=[i for i in range(N) if B>>i&1]
        for i in sites:features[i,]+=w
        for i,j in combinations(sites,2):features[i,j]+=w
    return features


def rectangle_contrast(H,U,V,v,counts,*,words):
    p=len(U);stencil=((0,p,1),(p//2,p,-2),(p,p,1),(0,0,-1),(p//2,0,2),(p,0,-1))
    terms=[];product=F(0)
    for P,Q,coefficient in stencil:
        face=complete_rectangle_face(H,U,V,P,Q);assert face['status']=='exact_algebraic_face'
        for k,B in enumerate(face['masks']):
            weight=coefficient*face['weight'];terms.append((B,weight))
            product+=weight*ell(B,H,v)*min(P,Q)
            for j,word in enumerate(words):
                actual_face_action(H,B,word,min(P,Q),counts,numeric=H<=8 and k==0 and j==0)
        counts['actualCompleteRectangleFixedCountFaces']+=1
    features=contrast_features(2*H,terms)
    assert all(value==0 for value in features.values())
    assert product==-F(p,2)*sum((v[s] for s in U),F(0))
    counts['independentAllQuadraticMomentAnnihilationChecks']+=len(features)
    counts['exactSixPointActualProductContrasts']+=1
    assert sum((w for B,w in terms if w>0),F(0))==4
    assert -sum((w for B,w in terms if w<0),F(0))==4


def tail_contrast(H,q,D,v,counts,*,words):
    terms=[];product=F(0)
    for P,Q,c in ((q,q,1),(q,0,-1),(0,q,-1),(0,0,1)):
        for tail_low,sign in ((True,1),(False,-1)):
            face=inert_tail_face(H,q,D,P,Q,tail_low);assert face['status']=='exact_algebraic_face'
            for B in face['masks']:
                weight=F(c*sign)*face['weight'];terms.append((B,weight))
                product+=weight*ell(B,H,v)*min(P,Q)
                # Independently verify that EVERY initial active binary
                # edge is in the core, with actual physical coordinates.
                active={(i,j) for i in range(H) for j in range(i,H)
                        if not B>>i&1 and B>>(H+j)&1}
                core={(i,j) for i in range(2*q,3*q) for j in range(3*q,4*q)
                      if not B>>i&1 and B>>(H+j)&1}
                assert active==core
                for j,word in enumerate(words):
                    actual_face_action(H,B,word,min(P,Q),counts,numeric=j==0)
            counts['actualTrueInertTailCoreCornerFaces']+=1
    features=contrast_features(2*H,terms)
    assert all(value==0 for value in features.values())
    assert product==2*q*sum((v[s] for s in D),F(0))
    assert sum((w for B,w in terms if w>0),F(0))==4
    assert -sum((w for B,w in terms if w<0),F(0))==4
    counts['independentAllQuadraticMomentAnnihilationChecks']+=len(features)
    counts['exactEightPointInertTailProductContrasts']+=1


def main():
    counts=Counter();rng=Random(448)
    # Complete ALL small full color words; ordinary numeric projection
    # checked too, including real within-class successful background.
    for H in range(3,7):
        words=tuple(permutations(range(H,2*H)))
        cases=[((0,1),(H-2,H-1))]
        if H>=4:cases.append(((1,2),(H-2,H-1)))
        for U,V in cases:
            v=[F(rng.randrange(-10,11),rng.randrange(1,6)) for _ in range(H)]
            rectangle_contrast(H,U,V,v,counts,words=words)
    # Larger all-face exact averages with additional full WORD histories.
    # Word samples validate structure only; ALL-size min(P,Q) proved
    # analytically by actual endpoint retirement and completion.
    for H in (8,9,12,15,16,24,31,32):
        q=H//8;p=2*q;M=H-p
        order=list(range(H,2*H));words=[tuple(order),tuple(reversed(order))]
        for _ in range(3):rng.shuffle(order);words.append(tuple(order))
        v=[F(rng.randrange(-30,31),rng.randrange(1,8)) for _ in range(H)]
        selected=signed_fixed_size_subset(v[:M],p);U=selected['indices'];V=tuple(range(M,H))
        rectangle_contrast(H,U,V,v,counts,words=tuple(words))
        for D in (tuple(range(M,H)),(M,),tuple(range(M,H,2))):
            tail_contrast(H,q,D,v,counts,words=tuple(words))
        counts['largerActualGeometryContrastFamilies']+=1
    # Mirror special case agrees with general rectangle, arbitrary signs.
    for H in range(4,33):
        T=(0,1);v=[F(rng.randrange(-20,21),3) for _ in range(H)]
        bound=complete_face_weight_budget(H,T,v)
        assert bound['oddProductContrast']==-sum((v[s] for s in T),F(0))
        for P,Q,c in bound['stencil']:
            a=complete_mirror_face(H,T,P,Q)
            b=complete_rectangle_face(H,T,tuple(H-1-s for s in T),P,Q)
            assert set(a['masks'])==set(b['masks'])
            counts['mirrorAndGeneralRectangleFaceAgreementChecks']+=1
    # Complete signed small arrays, not a random assumption about signs.
    for M in range(2,9):
        # Enumerate ternary weights for allM through7, bounded strideM8.
        total=3**M;stride=1 if M<=7 else 7
        for code in range(0,total,stride):
            num=code;v=[]
            for i in range(M):v.append(F(num%3-1));num//=3
            for p in range(1,M//2+1):
                selected=signed_fixed_size_subset(v,p);s=abs(selected['signedWeight'])
                brute=max(abs(sum((v[i] for i in U),F(0))) for U in combinations(range(M),p))
                assert s==brute and s>=F(p,2*M)*sum(map(abs,v),F(0))
                counts['completeSmallSignedFixedCardinalitySubsetChecks']+=1
    # Exact partition/norm/global-class price factors, including allN
    # residues modulo8; no huge action table is guessed here.
    for H in list(range(8,1001))+[10**6,10**12,10**30]:
        q=H//8;p=2*q;M=H-p;m=min(isqrt((H-1)//2),64)
        info=global_linear_action_class_floor(H,m)
        a=F(16*M,p*p);b=F(4,q)
        assert a+b==info['totalAbsoluteWeightPerBudget']==F(4*(H-q),q*q)
        assert info['relaxationFactor']==1+16*F(H*(H-q),q*q)<=3361
        if H%8==0:assert info['relaxationFactor']==897
        assert info['totalBudgetLower']*info['relaxationFactor']==info['harmonicBase']
        counts['allParameterPrefixTailGlobalClassFactorChecks']+=1
    # Constructive total-l1 selection inequalities on arbitrary growing
    # signed profiles; conditionalL is a lower required by face contrasts,
    # not the actual numeric input cost.
    for H in range(8,129):
        q=H//8;p=2*q;M=H-p
        for _ in range(8):
            v=[F(rng.randrange(-100,101),rng.randrange(1,9)) for _ in range(H)]
            selected=signed_fixed_size_subset(v[:M],p);su=abs(selected['signedWeight'])
            S0=sum((abs(t) for t in v[:M]),F(0));S1=sum((abs(t) for t in v[M:]),F(0))
            positive=[s for s in range(M,H) if v[s]>=0];negative=[s for s in range(M,H) if v[s]<0]
            D=max((positive,negative),key=lambda a:abs(sum((v[s] for s in a),F(0))))
            sd=abs(sum((v[s] for s in D),F(0)))
            L=max(F(p,8)*su,F(q,2)*sd)
            assert S0<=F(16*M,p*p)*L and S1<=F(4,q)*L
            assert S0+S1<=F(4*(H-q),q*q)*L
            counts['constructiveArbitrarySignedFullWeightMassNecessityChecks']+=1
    # No accidental virtual/ineligible complete block is accepted.
    assert complete_rectangle_face(20,range(10),range(10,20),5,5,max_masks=1)['status']=='UNKNOWN'
    try:complete_rectangle_face(8,(5,6),(2,3),1,1)
    except ValueError:counts['invalidGeometryRejections']+=1
    else:raise AssertionError('Unavailable rectangle accepted')
    try:inert_tail_face(8,1,(2,),1,1,True)
    except ValueError:counts['invalidGeometryRejections']+=1
    else:raise AssertionError('Non-inert tail accepted')
    assert counts['positiveWithinClassNumericBackgroundHistories']>0
    audit=dict(section=448,leanVerified=False,
               scope='ALL signed even unbounded spatial weights in Q2+ell_v*A_H require Omega(HlogH) certificate price; actual complete rectangle+binary-inert tail faces; not actual Shellsort cost lower',
               counts=dict(counts),globalCondition='S<=4(H-floor(H/8))*L/floor(H/8)^2; L>=((H-m^2)h_m/2)/(1+16H(H-q)/q^2)',
               factorAllH=3361,factorHMultiple8=897,
               finalBoundary='Closes447 unbounded-coefficient escape in THIS family. Actual FULL-macro O(H) mean, general nonlinear odd/history/localized-action methods and final original all-schedules matching remain open.')
    (ROOT/'scratch-root-complete-face-action-product-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
