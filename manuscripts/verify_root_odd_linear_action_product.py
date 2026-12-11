"""Independent447 genuine odd action product: literal FULL-word certificates.

No discovery/optimizer or frozen driver imports. Independently recomputes
all small mask fees/actions by standard insertion, checks rational new
and baseline certificates, same-input witnesses and scale identities.
Writes447audit only; no all-H certificate inferred from finite values.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations,combinations
from math import isqrt
from pathlib import Path
from random import Random
import json

from scratch_root_odd_linear_action_product import (
    odd_linear_action_table,required_spatial_weight_capacity)
from scratch_root_reflection_odd_binary_transport import reflect_complement_mask

ROOT=Path(__file__).resolve().parent


def run(values,word,marker=None):
    a=list(values);W=C=plus=minus=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<=key:break
                plus+=a[j-g]==marker;minus+=key==marker
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C,plus,minus


def make_marker_input(N,B,z):
    x=[None]*N;key=0
    for i in range(N):
        if B>>i&1:x[i]=key;key+=1
    marker=key;x[z]=key;key+=1
    for i in range(N):
        if x[i] is None:x[i]=key;key+=1
    assert sorted(x)==list(range(N))
    return tuple(x),marker


def actual_tables(H,counts):
    N=2*H;words=tuple(permutations(range(H,2*H)));A=[];wordA={};fee={};plustable={}
    for B in range(1<<N):
        binary=tuple(0 if B>>i&1 else 1 for i in range(N));total=0
        for j,word in enumerate(words):
            out,w,c,_,_=run(binary,word)
            assert w<=H
            assert all(out[i]<=binary[i] for i in range(H))
            assert all(out[i]>=binary[i] for i in range(H,N))
            wordA[B,j]=w;total+=w
            counts['literalFullBinaryWordMatchingActions']+=1
        A.append(F(total,len(words)))
    for B in range(1<<N):
        assert A[B]==A[reflect_complement_mask(N,B)]
        for z in range(N):
            if B>>z&1:continue
            x,marker=make_marker_input(N,B,z);p=s=0
            for j,word in enumerate(words):
                out,w,c,alpha,beta=run(x,word,marker)
                assert c==H*(H+1)//2
                initial_left=z<H;final_left=out.index(marker)<H
                assert alpha-beta==int(initial_left)-int(final_left)
                assert wordA[B|1<<z,j]-wordA[B,j]==beta-alpha
                assert abs(wordA[B|1<<z,j]-wordA[B,j])<=1
                p+=alpha;s+=beta
                counts['literalFullNumericMarkedEndpointAndRoleBalances']+=1
            fee[B,z]=F(p+s,2*len(words));plustable[B,z]=F(p,len(words))
            assert abs(A[B|1<<z]-A[B])<=1
            assert F(s-p,len(words))==A[B|1<<z]-A[B]
            counts['completeActualMacroCenteredFeeCells']+=1
    return A,fee,plustable,words


def qtable(N,pairs,coeff):
    a=list(map(F,coeff));out=[]
    for B in range(1<<N):
        v=sum((a[1+i] for i in range(N) if B>>i&1),F(0))
        v+=sum((a[1+N+k] for k,(i,j) in enumerate(pairs) if B>>i&1 and B>>j&1),F(0))
        out.append(v)
    assert out[0]==out[-1]==0
    return out


def main():
    counts=Counter();rng=Random(447);tables={}
    for H in (1,2,3,4):
        A,fee,plus,words=actual_tables(H,counts);tables[H]=(A,fee,plus,words)
        N=2*H
        for _ in range(12):
            v=[F(rng.randrange(-20,21),rng.randrange(1,7)) for _ in range(H)]
            cert=odd_linear_action_table(v,A)
            assert cert['status']=='exact_algebraic_candidate'
            R=cert['potential'];S=sum(map(abs,v),F(0));assert cert['sumDerivativeCaps']==4*H*S
            assert R[0]==R[-1]==0
            for B in range(1<<N):
                assert R[reflect_complement_mask(N,B)]==-R[B]
                for z in range(N):
                    if B>>z&1:continue
                    nxt=B|1<<z;w=v[min(z,N-1-z)]
                    ell=sum((v[s]*(int(B>>s&1)+int(B>>(N-1-s)&1)-1) for s in range(H)),F(0))
                    derivative=ell*(A[nxt]-A[B])+w*A[nxt]
                    assert derivative==R[nxt]-R[B]
                    assert abs(derivative)<=S+H*abs(w)
                    counts['arbitrarySignedProductRuleParityAndCoordinateCapacityChecks']+=1
    H=4;N=8;A,fee,plus,words=tables[H]
    new=json.loads((ROOT/'scratch-root-odd-action-product-h4-certificate.json').read_text(encoding='utf-8'))
    assert new['status']=='exact' and new['H']==H
    coeff=list(map(F,new['coefficients']));pairs=list(map(tuple,new['pairs']))
    start=1+N+len(pairs);c=coeff[0];v=coeff[start:]
    assert c==F(45,64) and v==[F(1,4)]*4
    Q=qtable(N,pairs,coeff);Qodd=[(Q[B]-Q[reflect_complement_mask(N,B)])/2 for B in range(1<<N)]
    product=odd_linear_action_table(v,A);R=product['potential'];P=[q+r for q,r in zip(Qodd,R)]
    assert all(R[B]==F(B.bit_count()-H,H)*A[B] for B in range(1<<N))
    assert P[0]==P[-1]==0 and all(P[reflect_complement_mask(N,B)]==-P[B] for B in range(1<<N))
    for B in range(1<<N):
        for z in range(N):
            if B>>z&1:continue
            nxt=B|1<<z
            assert fee[B,z]<=c+Q[nxt]-Q[B]+R[nxt]-R[B]
            assert fee[B,z]<=c+P[nxt]-P[B]
            # Actual446 smaller/larger gauge, SAME full word law.
            Psi=[P[B]-A[B]/2,P[nxt]-A[nxt]/2]
            assert plus[B,z]<=c+Psi[1]-Psi[0]
            counts['exactH4NewOddTransportProductAllActualRankEdges']+=1
    # Supplied new dual only needs to agree with actual fees; true lower
    # is independently obtained from ONE actual halfrotation source.
    for row in new['dualRows']:
        assert F(row['centeredFee'])==fee[row['lowMask'],row['marker']]
        assert F(row['weight'])>=0
        counts['newSuppliedDualRowsActualFeeCrosschecks']+=1
    x=tuple(range(H,N))+tuple(range(H));actual=[]
    for word in words:
        out,w,C,_,_=run(x,word);actual.append(w)
        assert C==10
        counts['independentActualHalfrotationFullInsertionWords']+=1
    mean=F(sum(actual),len(words));assert mean==N*c==F(45,8)
    # A full rank path through the ACTUAL fee table realizes this same
    # word-averaged input cost, independently of the polynomial basis.
    B=0;pathfee=F(0)
    for key in range(N):
        z=x.index(key);pathfee+=fee[B,z];B|=1<<z
    assert pathfee==mean
    # ALLordinary8-input rank paths are separately checked; no max of
    # independently attained positions is substituted for a source.
    best=F(-1);attainer=None
    for x0 in permutations(range(N)):
        position=[0]*N
        for i,key in enumerate(x0):position[key]=i
        B=0;total=F(0)
        for z in position:total+=fee[B,z];B|=1<<z
        assert total<=N*c
        if total>best:best=total;attainer=x0
        counts['completeOrdinaryH4SameInputRankPathUpperChecks']+=1
    assert best==mean
    # Baseline pure-centered quadratic exact optimum: primal table plus
    # independent exact dual feature moments at the SAME actual fees.
    old=json.loads((ROOT/'scratch-root-centered-quadratic-h4-baseline-certificate.json').read_text(encoding='utf-8'))
    oldc=F(old['price']);oldP=list(map(F,old['oddPotentialTable']))
    assert oldc==F(139,192) and oldP[0]==oldP[-1]==0
    mobius=oldP[:]
    for i in range(N):
        for B in range(1<<N):
            if B>>i&1:mobius[B]-=mobius[B^(1<<i)]
    assert all(not v for B,v in enumerate(mobius) if B.bit_count()>2)
    for B in range(1<<N):
        for z in range(N):
            if B>>z&1:continue
            assert fee[B,z]<=oldc+oldP[B|1<<z]-oldP[B]
            counts['exactH4BaselinePureCenteredQuadraticPrimalEdges']+=1
    mass=[F(0)]*N;pairmass={p:F(0) for p in combinations(range(N),2)};weight=dualvalue=F(0)
    for row in old['dualRows']:
        B=row['lowMask'];z=row['marker'];w=F(row['weight']);r=fee[B,z]
        assert w>=0 and r==F(row['centeredFee'])
        weight+=w;dualvalue+=w*r;mass[z]+=w
        for i in range(N):
            if B>>i&1:pairmass[tuple(sorted((i,z)))]+=w
        counts['exactBaselineRationalDualAllQuadraticMomentRows']+=1
    assert weight==1 and all(a==F(1,N) for a in mass+list(pairmass.values()))
    assert dualvalue==oldc and N*oldc-mean==F(1,6)
    # Capacity theorem on the actual new feasible table and several
    # signed variants. This is a class condition, not a cost bound.
    for m in (1,):
        condition=required_spatial_weight_capacity(H,m,N*c)
        S=sum(map(abs,v),F(0));assert N*c+4*H*S>=condition['harmonicQuadraticRelaxationFloor']
        assert S>=condition['totalAbsolutePairWeightLower']
        counts['newExactCertificateActualCoefficientScaleConditions']+=1
    for Hn in list(range(3,2001))+[10**6,10**12,10**30]:
        m=isqrt((Hn-1)//2);assert Hn>=m*m+1
        if Hn<=2000:
            condition=required_spatial_weight_capacity(Hn,m,Hn)
            h=sum((F(1,j) for j in range(1,m+1)),F(0))
            assert condition['unclippedLower']==F(Hn-m*m,8*Hn)*h-F(1,4)
        counts['allParameterSpatialCoefficientNecessityFormulaChecks']+=1
    # Completely explicit finite method obstruction to extending the
    # successful R=(|B|-H)A/H formula with targetL<=2H. No enormous
    # action table or same-input cost lower is fabricated.
    Hhuge=2**56;mhuge=2**24
    h_lower=F(1)+F(24,2) # each dyadic harmonic block contributes >=1/2
    assert mhuge*mhuge==Hhuge//256 and h_lower==13
    required_floor=F(Hhuge-mhuge*mhuge,2)*h_lower
    assert required_floor==F(3315,512)*Hhuge>6*Hhuge
    counts['explicitFiniteScaleBoundedScalarCertificateObstructions']+=1
    # Endpoint products telescope to ZERO on every path, even when their
    # independent coordinate maxima are large. Check actual signed v.
    for _ in range(200):
        order=list(range(N));rng.shuffle(order);B=0;sumR=F(0)
        for z in order:sumR+=R[B|1<<z]-R[B];B|=1<<z
        assert sumR==0
        counts['sameInputZeroEndpointOddRepairTelescopes']+=1
    assert odd_linear_action_table([1]*20,[],max_masks=10)['status']=='UNKNOWN'
    assert odd_linear_action_table([1],[])['status']=='UNKNOWN'
    try:odd_linear_action_table([1,0],[0,2]+[0]*14)
    except ValueError:counts['invalidNonEvenActionRejections']+=1
    else:raise AssertionError('Invalid macro action accepted')
    audit=dict(section=447,leanVerified=False,
               scope='Genuine odd linear-times-actual-action H4 exact finite certificate; ALL-H necessary spatial coefficient growth, no uniform asymptotic upper',
               counts=dict(counts),H4=dict(totalPrice=str(N*c),normalizedPrice=str(c),pairWeights=list(map(str,v)),
                                         totalAbsolutePairWeight=str(sum(map(abs,v),F(0))),actualMaximum=str(best),
                                         halfrotationWitness=list(x),anotherAttainingInput=list(attainer),
                                         pureCenteredQuadraticBudget=str(N*oldc),strictImprovement=str(N*oldc-mean)),
               proofBoundary='All-H condition only necessary: L+4H*sum|v_s| >= (H-m^2)h_m/2; unbounded spatial weights and nonlinear odd corrections remain possible')
    (ROOT/'scratch-root-odd-linear-action-product-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
