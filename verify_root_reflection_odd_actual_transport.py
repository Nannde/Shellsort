"""Independent actual arbitrary-word reflection/gauge/odd-normal-form audit.

No discovery/optimizer or frozen verifier imports. Literal standard
insertion counts both rank endpoints and comparisons; binary actions
use independent actual binary insertion. Writes446audit only.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations,product,combinations
from pathlib import Path
from random import Random
import json

from scratch_root_reflection_odd_binary_transport import (
    reflect_complement_mask,reflection_odd_normal_form,
    residue_checkpoint_energy,even_transport_quadratic_budget_floor,
    normalized_remainder_derivative_caps)
from scratch_root_binary_abel_rank_gauge import marked_endpoint_fees,binary_abel_action
from scratch_root_quadratic_mask_budget_obstruction import translated_source

ROOT=Path(__file__).resolve().parent


def reverse_complement(x):return tuple(len(x)-1-v for v in reversed(x))


def literal(x,word):
    a=list(x);N=len(a);plus=[0]*N;minus=[0]*N;W=C=0;checkpoints=[tuple(a)]
    perpass=[]
    for g in word:
        p=[0]*N;s=[0]*N;w=c=0
        for i in range(g,N):
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<key:break
                p[a[j-g]]+=1;s[key]+=1;a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        assert sum(p)==sum(s)==w
        plus=[u+v for u,v in zip(plus,p)];minus=[u+v for u,v in zip(minus,s)]
        W+=w;C+=c;checkpoints.append(tuple(a));perpass.append(dict(plus=p,minus=s,W=w,C=c))
    return dict(output=tuple(a),W=W,C=C,plus=plus,minus=minus,checkpoints=checkpoints,perpass=perpass)


def binary_trace(N,low,word):
    a=[0 if low>>i&1 else 1 for i in range(N)];outputs=[low];fees=[]
    for g in word:
        w=0
        for i in range(g,N):
            key=a[i];j=i
            while j>=g and a[j-g]>key:
                a[j]=a[j-g];j-=g;w+=1
            a[j]=key
        outputs.append(sum(1<<i for i,v in enumerate(a) if v==0));fees.append(w)
    return outputs,fees


def marker_input(N,low,z):
    a=[None]*N;key=0
    for i in range(N):
        if low>>i&1:a[i]=key;key+=1
    marker=key;a[z]=key;key+=1
    for i in range(N):
        if a[i] is None:a[i]=key;key+=1
    assert sorted(a)==list(range(N))
    return tuple(a),marker


def fee_and_action_tables(N,wordlaw,counts):
    size=1<<N;A=[];plus={};minus={};traces={}
    total=sum((F(w) for word,w in wordlaw),F(0));assert total==1
    for B in range(size):
        A.append(sum((F(weight)*sum(binary_trace(N,B,word)[1]) for word,weight in wordlaw),F(0)))
        for z in range(N):
            if B>>z&1:continue
            x,marker=marker_input(N,B,z);p=s=F(0)
            for word,weight in wordlaw:
                trace=literal(x,word);p+=F(weight)*trace['plus'][marker];s+=F(weight)*trace['minus'][marker]
                counts['literalActualMaskEndpointWordHistories']+=1
                oracle=marked_endpoint_fees([i for i in range(N) if B>>i&1],z,word)
                assert trace['plus'][marker]==oracle['larger']
                assert trace['minus'][marker]==oracle['smaller']
                counts['safe434OracleVsLiteralBothEndpointChecks']+=1
            plus[B,z]=p;minus[B,z]=s
            assert p>=0 and s>=0
    for B in range(size):
        tau=reflect_complement_mask(N,B);assert A[B]==A[tau]
        for z in range(N):
            if B>>z&1:continue
            J=reflect_complement_mask(N,B|1<<z);zz=N-1-z
            assert plus[J,zz]==minus[B,z]
            assert minus[B,z]-plus[B,z]==A[B|1<<z]-A[B]
            counts['completeActualExpectedReflectionAndGaugeEdges']+=1
    return A,plus,minus


def longest_prefix(N,fees):
    size=1<<N;D=[None]*size;D[0]=F(0)
    for B in range(size):
        for z in range(N):
            if B>>z&1:continue
            nxt=B|1<<z;v=D[B]+fees[B,z]
            D[nxt]=v if D[nxt] is None else max(D[nxt],v)
    c=D[-1]/N;P=[v-c*B.bit_count() for B,v in enumerate(D)]
    assert P[0]==P[-1]==0
    return c,P


def main():
    counts=Counter();rng=Random(446);comparisoncounter=[]
    # ALL ordinary small inputs, arbitrary orders/repeats and long chains.
    for N in range(2,7):
        words=[(),(1,),(2,1),(N+2,2,1,1),(3,1,2),(2,3,2,1),(1,2,1,3,2)]
        for x in permutations(range(N)):
            for word in words:
                a=literal(x,word);b=literal(reverse_complement(x),word)
                assert a['W']==b['W']
                assert all(reverse_complement(y)==z for y,z in zip(a['checkpoints'],b['checkpoints']))
                assert a['plus']==list(reversed(b['minus']))
                assert a['minus']==list(reversed(b['plus']))
                for p,s in zip(a['perpass'],b['perpass']):
                    assert p['W']==s['W'] and p['plus']==list(reversed(s['minus']))
                    counts['actualPerPassBothEndpointReflectionChecks']+=1
                if a['C']!=b['C'] and not comparisoncounter:
                    comparisoncounter.append(dict(input=x,word=word,C=a['C'],mirrorC=b['C']))
                counts['completeOrdinaryWholeWordReflectionHistories']+=1
    assert comparisoncounter # no implicit comparison symmetry claim
    # Unequal chain sizes/nondivisor residue projections at actual
    # checkpoint transport, including nonlinear scalar functions thereof.
    for N in range(2,10):
        word=(N+1,3,2,5,1,2)
        for B in range(1<<N):
            tau=reflect_complement_mask(N,B)
            a,af=binary_trace(N,B,word);b,bf=binary_trace(N,tau,word)
            assert af==bf and all(reflect_complement_mask(N,u)==v for u,v in zip(a,b))
            source=binary_abel_action([i for i in range(N) if B>>i&1],word)
            assert source['action']==sum(af) and list(source['mass'])==[sum(i for i in range(N) if mask>>i&1) for mask in a]
            for u,v in zip(a,b):
                for d in range(1,N+3):
                    e=residue_checkpoint_energy(N,u,d);ee=residue_checkpoint_energy(N,v,d)
                    assert e==ee and e>=0
                    counts['actualCheckpointUnequalResidueEnergyEvennessChecks']+=1
            counts['completeBinaryWholeWordInvolutionTrajectories']+=1
    cases=[]
    for N in range(2,7):
        cases.extend([(N,[((3,2,1,2),F(1))]),
                      (N,[((2,1),F(1,3)),((3,1,2,1),F(2,3))])])
    for H in (2,3):
        words=tuple(permutations(range(H,2*H)))
        cases.append((2*H,[(w,F(1,len(words))) for w in words]))
    h3=None
    for N,law in cases:
        A,plus,minus=fee_and_action_tables(N,law,counts);size=1<<N
        # Arbitrary actual nonquadratic table certificate from longest
        # path, then exact symmetrization of ALL deficits. This is only
        # verification of normal form, not a claimed efficient bound.
        c,P=longest_prefix(N,plus)
        normal=reflection_odd_normal_form(N,P,A);assert normal['status']=='exact_algebraic_normal_form'
        H=normal['oddPotential'];Pc=normal['canonicalLargerPotential']
        for B in range(size):
            for z in range(N):
                if B>>z&1:continue
                nxt=B|1<<z;J=reflect_complement_mask(N,nxt);zz=N-1-z
                d=c+P[nxt]-P[B]-plus[B,z]
                dm=c+P[J|1<<zz]-P[J]-plus[J,zz]
                canonical=c+Pc[nxt]-Pc[B]-plus[B,z]
                centered=c+H[nxt]-H[B]-(plus[B,z]+minus[B,z])/2
                assert min(d,dm,canonical,centered)>=0
                assert canonical==centered==(d+dm)/2
                counts['allActualEdgeDeficitAveragingAndFeasibleNormalForms']+=1
        # Arbitrary signed quadratic PLUS a genuinely nonlinear EVEN
        # function of actual energy/action values; no magnitude bound.
        coeff=[F(rng.randrange(-8,9),3) for _ in range(N)]
        pairs={p:F(rng.randrange(-7,8),5) for p in combinations(range(N),2)}
        Q=[];E=[]
        for B in range(size):
            q=sum((coeff[i] for i in range(N) if B>>i&1),F(0))+sum((v for (i,j),v in pairs.items() if B>>i&1 and B>>j&1),F(0))
            energy=F(0)
            for word,weight in law:
                traj,fees=binary_trace(N,B,word)
                energy+=F(weight)*sum(((-1)**j*(j+1)*residue_checkpoint_energy(N,t,3) for j,t in enumerate(traj)),F(0))
            # action coefficient and odd powers nonlinear; E is EVEN
            # under the INPUT involution because its scalar inputs are.
            Q.append(q);E.append(10**6*A[B]+(energy-2*A[B])**3-energy**2)
        assert all(E[B]==E[reflect_complement_mask(N,B)] for B in range(size))
        n=reflection_odd_normal_form(N,[q+e for q,e in zip(Q,E)],A)
        for B in range(size):
            tau=reflect_complement_mask(N,B)
            assert n['oddPotential'][B]==(Q[B]-Q[tau])/2
            counts['arbitrarilyLargeSignedNonlinearEvenTransportCancellationChecks']+=1
        # Quantitative odd-remainder requirement, with its endpoint
        # transferred to the quadratic part before any envelope bound.
        Qodd=n['oddPotential'];R=[h-q for h,q in zip(H,Qodd)];delta=R[-1]-R[0]
        transfer=[delta*(F(B.bit_count(),N)-F(1,2)) for B in range(size)]
        Qpaid=[q+t for q,t in zip(Qodd,transfer)];R=[r-t for r,t in zip(R,transfer)]
        assert R[-1]==R[0] and all(R[reflect_complement_mask(N,B)]==-R[B] for B in range(size))
        caps=normalized_remainder_derivative_caps(N,R);K=caps['coordinateCaps']
        envelope=[max((plus[B,z]+minus[B,z])/2 for B in range(size) if not B>>z&1) for z in range(N)]
        assert sum(envelope,F(0))<=2*(N*c+Qpaid[-1]-Qpaid[0]+sum(K,F(0)))
        assert Qpaid[-1]-Qpaid[0]==H[-1]-H[0]
        for B in range(size):
            for z in range(N):
                if B>>z&1:continue
                nxt=B|1<<z;r=(plus[B,z]+minus[B,z])/2
                assert R[nxt]-R[B]<=K[z]
                assert r<=c+Qpaid[nxt]-Qpaid[B]+K[z]
                counts['exactOddRemainderEnvelopeNecessaryCapacityChecks']+=1
        if N==6 and len(law)==6:h3=(A,plus,minus)
    # Exact small positive calibration: action correction removes445's
    # H3 finite overprice, while asymptotic obstruction still holds.
    cert=json.loads((ROOT/'scratch-root-centered-quadratic-h3-transport-certificate.json').read_text(encoding='utf-8'))
    assert cert['H']==3 and F(cert['price'])==F(2,3);A,plus,minus=h3
    H=list(map(F,cert['oddPotentialTable']));P=[h-a/2 for h,a in zip(H,A)];N=6;c=F(2,3)
    assert H[0]==H[-1]==0 and all(H[reflect_complement_mask(N,B)]==-H[B] for B in range(64))
    # Independent Mobius transform verifies Qdegree<=2, not just a table
    # claiming it is quadratic.
    coeff=H[:]
    for i in range(N):
        for B in range(64):
            if B>>i&1:coeff[B]-=coeff[B^(1<<i)]
    assert all(not v for B,v in enumerate(coeff) if B.bit_count()>2)
    for B in range(64):
        for z in range(N):
            if B>>z&1:continue
            nxt=B|1<<z;r=(plus[B,z]+minus[B,z])/2
            assert r<=c+H[nxt]-H[B]
            assert plus[B,z]<=c+P[nxt]-P[B]
            counts['exactH3CenteredQuadraticAndNonlinearActionPrimalEdges']+=1
    # Certificate lower from actual source, no synthetic dual needed.
    best=F(-1);attainer=None;law=tuple(permutations((3,4,5)))
    for x in permutations(range(6)):
        mean=sum((F(literal(x,w)['W']) for w in law),F(0))/6
        low=0;position=[0]*6
        for i,key in enumerate(x):position[key]=i
        gross=centered=F(0)
        for z in position:
            gross+=plus[low,z];centered+=(plus[low,z]+minus[low,z])/2;low|=1<<z
        assert mean==gross==centered
        if mean>best:best=mean;attainer=x
        counts['allH3ActualWholeInputCenteredTelescopes']+=1
    assert best==4 and N*c==best
    # Actual position witness centered fee: all background kept by392
    # exact oracle434 on fixed words for m1/2; enumerate full law
    # restriction m^2colors via numerical active matching for m3.
    harmonic_witness=[]
    for m in (1,2,3):
        Hn=2*m*m+2;harmonic=sum((F(1,k) for k in range(1,m+1)),F(0))
        for k in (0,Hn-1-m*m):
            for reflect in (False,True):
                s=translated_source(Hn,m,k,reflect=reflect);x=s['input'];marker=s['markerRank']
                Ptotal=Stotal=0;words=tuple(permutations(range(1,m*m+1)))
                for word in words:
                    a=list(x);p=t=0
                    for d in word:
                        for i in range(Hn-d):
                            j=Hn+i+d
                            if a[i]>a[j]:
                                p+=a[i]==marker;t+=a[j]==marker;a[i],a[j]=a[j],a[i]
                    Ptotal+=p;Stotal+=t
                    counts['actualHarmonicBothEndpointRestrictedFullLawHistories']+=1
                r=F(Ptotal+Stotal,2*len(words));assert r==harmonic/2
                harmonic_witness.append(dict(H=Hn,m=m,k=k,reflected=reflect,position=s['markerPosition'],centeredFee=str(r)))
        bound=even_transport_quadratic_budget_floor(Hn,m)
        assert bound['quadraticTotalBudgetLower']==F(Hn-m*m,2)*harmonic
        counts['exactAllParameterEvenTransportClassHarmonicFloors']+=1
    # Retained ideal domain involution, independent positional predecessor
    # test. This preserves entrance constraints, not its acquisition fee.
    for N in range(2,11):
        for gens in ((2,3),(3,4),(4,6),(2,),(3,5,7)):
            for B in range(1<<N):
                isideal=all(i-g<0 or B>>(i-g)&1 for i in range(N) if B>>i&1 for g in gens)
                J=reflect_complement_mask(N,B)
                reflectedideal=all(i-g<0 or J>>(i-g)&1 for i in range(N) if J>>i&1 for g in gens)
                assert isideal==reflectedideal
                counts['retainedPosetIdealReflectionDomainChecks']+=1
    assert reflection_odd_normal_form(30,[],[],max_masks=100)['status']=='UNKNOWN'
    assert reflection_odd_normal_form(3,[],[])['status']=='UNKNOWN'
    try:reflection_odd_normal_form(3,[0]*8,[0,1,0,0,0,0,0,0])
    except ValueError:counts['invalidNonEvenActionRejections']+=1
    else:raise AssertionError('Invalid action accepted')
    audit=dict(section=446,leanVerified=False,
               scope='Arbitrary actual whole-word reflection-odd binary transport normal form; quadratic INITIAL mask + ANY EVEN nonlinear transport still needs Omega(HlogH) macro certificate price, not actual cost lower',
               counts=dict(counts),comparisonSymmetryCounterexample=comparisoncounter,
               H3ActionCorrectedCertificate=dict(normalizedPrice='2/3',totalBudget='4',actualMaximum=str(best),attainingInput=attainer,
                                                largerPotential='reflection-odd quadratic H minus expected actual binary action/2',
                                                previous445PureQuadraticBudget='55/12'),
               actualCenteredHarmonicWitnesses=harmonic_witness)
    (ROOT/'scratch-root-reflection-odd-actual-transport-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(section=446,counts=dict(counts),H3ActionCorrectedCertificate=audit['H3ActionCorrectedCertificate'],
                         comparisonSymmetryCounterexample=comparisoncounter),ensure_ascii=False))


if __name__=='__main__':main()
