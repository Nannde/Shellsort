"""Independent538 actual numerical ranks, signed shared maxima, and paid lifts."""
from fractions import Fraction as F
from itertools import combinations,permutations
from collections import Counter
from random import Random
from pathlib import Path
import json
from scratch_root_binary_signed_energy_profile import (
    nearest_odd,edge_step,local_energy_fee,trajectory_profile,maximizing_template,
    signed_history_maximum,proof_frame_refund,abel_energy_terms,intrinsic_signed_support,
    lifted_signed_history_maximum,first_binary_phase_maximum,
)


def entries(n,odd=None):
    for A in combinations(range(n),(n+1)//2):
        aset=set(A);aa=iter(A);bb=iter(v for v in range(n) if v not in aset)
        x=tuple(next(aa) if i%2==0 else next(bb) for i in range(n))
        if odd is None or all(x[i]<x[i+odd] for i in range(n-odd)):yield x


def local_state(x,d):
    u=[0]*len(x);Q=0
    for r in range(min(d,len(x))):
        vals=x[r::d];rr={v:j for j,v in enumerate(sorted(vals))}
        for j,v in enumerate(vals):u[r+d*j]=j-rr[v];Q+=(j-rr[v])**2
    return F(d*Q,2),u


def walk(x):
    site=[0]*len(x)
    for i,a in enumerate(x):site[a]=i
    H=[0]
    for i in site:H.append(H[-1]+(1 if i%2==0 else -1))
    return H,site


def occupation(x):
    H,_=walk(x);up=Counter();down=Counter()
    for a,b in zip(H,H[1:]):
        (up if b>a else down)[min(a,b)]+=1
    occ=Counter()
    for e in up.keys()|down.keys():
        assert up[e]-down[e]==int(len(x)%2 and e==0)
        occ[e]=min(up[e],down[e])
    assert sum(occ.values())==len(x)//2
    return occ


def run(x,word):
    x=list(x);states=[tuple(x)];W=C=B=0;stages=[]
    for g in word:
        w=c=b=0
        for i in range(g,len(x)):
            b+=1;key=x[i];j=i
            while j>=g:
                c+=1
                if x[j-g]<key:break
                x[j]=x[j-g];j-=g;w+=1
            x[j]=key
        stages.append((w,c,b));W+=w;C+=c;B+=b;states.append(tuple(x))
    return tuple(x),W,C,B,states,stages


def objective(x,word,terms,alpha=1):
    _,w,c,b,states,stages=run(x,word)
    return F(alpha)*w+sum((a*local_state(states[t],d)[0] for t,d,a in terms),F(0))


def main():
    out=dict(status='passed');rng=Random(538);inputs=key_checks=energy_checks=0
    for n in range(1,13):
        for x in entries(n):
            H,sites=walk(x);occ=occupation(x)
            for d in range(1,n+4):
                E,u=local_state(x,d)
                for rank,p in enumerate(sites):
                    if d%2==0:assert u[p]==0
                    else:
                        e=min(H[rank],H[rank+1]);sgn=1 if H[rank+1]>H[rank] else -1
                        assert u[p]==sgn*nearest_odd(e,d)
                    key_checks+=1
                fee=sum((n_e*local_energy_fee(e,d) for e,n_e in occ.items()),F(0))
                assert E==fee;energy_checks+=1
            inputs+=1
    out.update(exhaustiveTwoSortedOrdinaryInputs=inputs,exactLocalRankDisplacements=key_checks,
               exactSamePathAllFrameEnergies=energy_checks)
    print(json.dumps(dict(stage='local ranks and joint energy path passed',inputs=inputs)),flush=True)

    refund_checks=0
    for g in range(1,54):
        for d in range(1,g+1):
            if g%d:continue
            for e in range(-150,151):
                z=proof_frame_refund(e,g,d)
                assert z['paired_energy_bill']==z['paired_moves']+z['paired_rank_excess']
                refund_checks+=1
    out['nonnegativeAllDividingFrameEdgeRefunds']=refund_checks

    maxima=histories=attainers=shared=refund_actual=0
    for n in range(2,11):
        all_x=list(entries(n))
        for case in range(18):
            word=tuple(rng.randrange(1,n) for _ in range(rng.randrange(0,6)))
            terms=tuple((rng.randrange(len(word)+1),rng.randrange(1,n+4),
                         F(rng.randrange(-5,6),rng.randrange(1,5))) for _ in range(5))
            alpha=F(rng.randrange(-2,4),rng.randrange(1,4))
            odd=(None,3,5,9,15)[case%5]
            z=signed_history_maximum(n,word,terms,move_coefficient=alpha,held_odd=odd)
            valid=[x for x in all_x if odd is None or all(x[i]<x[i+odd] for i in range(n-odd))]
            vals=[]
            for x in valid:
                v=objective(x,word,terms,alpha);vals.append(v)
                occ=occupation(x)
                assert v==sum((n_e*z['profile'][abs(e)] for e,n_e in occ.items()),F(0));shared+=1
                histories+=1
            assert z['maximum']==max(vals)
            assert objective(z['input'],word,terms,alpha)==z['maximum']
            assert all(z['input'][i]<z['input'][i+2] for i in range(n-2))
            if odd is not None:assert all(z['input'][i]<z['input'][i+odd] for i in range(n-odd))
            maxima+=1;attainers+=1
            frames=tuple(rng.choice([d for d in range(1,g+1) if g%d==0]) for g in word)
            bill_terms=abel_energy_terms(word,frames)
            bill_profile=trajectory_profile(n//2,word,bill_terms,move_coefficient=0)['profile']
            moves_profile=trajectory_profile(n//2,word)['profile']
            for x in valid[:5]:
                y,w,c,b,states,stages=run(x,word);occ=occupation(x);excess=F(0)
                for t,(g,d) in enumerate(zip(word,frames)):
                    drop=(local_state(states[t],d)[0]-local_state(states[t+1],d)[0])/g
                    assert drop>=stages[t][0]
                    edge_refund=sum((n_e*proof_frame_refund(
                        # Transport this ORIGINAL edge through the real prefix.
                        _edge_prefix(e,word[:t]),g,d)['paired_rank_excess']
                        for e,n_e in occ.items()),F(0))
                    assert drop-stages[t][0]==edge_refund;excess+=edge_refund;refund_actual+=1
                assert sum((n_e*(bill_profile[abs(e)]-moves_profile[abs(e)]) for e,n_e in occ.items()),F(0))==excess
    out.update(exactFiniteSignedWholeHistoryMaxima=maxima,independentActualHistoryObjectives=histories,
               sameInputSignedOccupationIdentities=shared,ordinarySignedMaximizers=attainers,
               actualSameHistoryLocalRankRefunds=refund_actual)
    print(json.dumps(dict(stage='signed whole-history maxima passed',maxima=maxima)),flush=True)

    # A uniform support bound with an explicit COMMON-source finite bridge loss.
    intrinsic=0
    for r in (1,3,7,15,31):
        word=(9,4,5,3,1)
        terms=((0,1,F(-1,3)),(2,3,F(2,5)),(4,5,F(-7,4)))
        z=intrinsic_signed_support(r,word,terms)
        for n in (32,65,128,1025):
            m=n//2;k=z['critical_edge']
            if k>m:continue
            src=maximizing_template(n,k)['input']
            value=objective(src,word,terms)
            loss=z['critical_prefix_loss']+(n%2)*z['odd_endpoint_loss']
            assert n*z['density']-value==loss
            optimum=signed_history_maximum(n,word,terms,held_odd=r)
            assert value<=optimum['maximum']<=n*z['density'];intrinsic+=1
    out['allNIntrinsicJointSupportAndExactBridgeLoss']=intrinsic

    # Finite physical divisor atoms, including unequal chain sizes and vacuous local gaps.
    lifts=lift_max=physical_histories=0
    for h in (1,2,3,5,8):
        for n in (7,12,21,40,67):
            word=tuple(g for g in (9,4,5,3,1) if h*g<n)
            terms=((0,1,F(-1,3*h)),(len(word)//2,3,F(2,h)),
                   (len(word),5,F(-3,2*h)))
            z=lifted_signed_history_maximum(n,h,word,terms,held_odd=15)
            x=z['input'];actual_terms=tuple((t,h*d,a) for t,d,a in terms)
            assert tuple(sorted(x))==tuple(range(n))
            assert all(x[i]<x[i+2*h] for i in range(n-2*h))
            assert all(x[i]<x[i+15*h] for i in range(n-15*h))
            assert objective(x,z['word'],actual_terms)==z['maximum'];lifts+=1
            for _ in range(3):
                a=list(range(n));rng.shuffle(a)
                prefix=tuple(g for g in (2*h,15*h) if g<n);y=run(a,prefix)[0]
                assert objective(y,z['word'],actual_terms)<=z['maximum'];physical_histories+=1
    # Independent enumeration of the full retained image, rather than only templates.
    for n,h in ((5,2),(6,2),(7,3)):
        word=(1,);terms=((0,1,F(-1,2)),(1,3,F(2)))
        z=lifted_signed_history_maximum(n,h,word,terms)
        actual_terms=tuple((t,h*d,a) for t,d,a in terms)
        raw=max(objective(x,z['word'],actual_terms) for x in permutations(range(n))
                if all(x[i]<x[i+2*h] for i in range(n-2*h)))
        assert raw==z['maximum'];lift_max+=1
    out.update(exactUnequalDivisorLiftAttainers=lifts,allOrdinaryPhysicalImageMaxima=lift_max,
               paidActualPrefixConditionalHistories=physical_histories)

    phases=phase_max=0
    for n,h in ((5,2),(12,3),(19,4),(40,1),(41,3)):
        suffix=tuple(g for g in (9,5,3,1) if h*g<n)
        z=first_binary_phase_maximum(n,h,suffix)
        y,w,c,b,states,stages=run(z['input'],z['word'])
        assert w==z['moves_maximum'] and c<=z['comparisons_upper'] and b==z['scans']
        assert w+c+b<=z['total_upper']
        if 2*h<n:assert stages[0][0]==stages[0][1]==z['first_move_maximum']
        if z['sorts_all_inputs']:assert y==tuple(range(n))
        phases+=1
    for n in range(2,8):
        for h in range(1,n):
            suffix=(1,) if h<n else ()
            z=first_binary_phase_maximum(n,h,suffix)
            actual=max(run(x,z['word'])[1] for x in permutations(range(n)))
            assert actual==z['moves_maximum'];phase_max+=1
    out.update(paidFirstPhaseCommonOriginalAttainers=phases,allOriginalInputExactPhaseMaxima=phase_max)

    n=60;r=21;word=(9,5,3,1);frames=(1,1,1,1);terms=abel_energy_terms(word,frames)
    joint=signed_history_maximum(n,word,terms,move_coefficient=0,held_odd=r)['maximum']
    independent=F(0);rr=r
    for g,d in zip(word,frames):
        independent+=signed_history_maximum(n,(g,),((0,d,F(1,g)),(1,d,F(-1,g))),
                    move_coefficient=0,held_odd=rr)['maximum']
        if g%2:rr=min(rr,g)
    actual=signed_history_maximum(n,word,held_odd=r)['maximum']
    refund=signed_history_maximum(n,word,terms,move_coefficient=-1,held_odd=r)['maximum']
    assert independent==397 and joint==297 and refund==234 and actual==111
    assert joint-refund==63<actual
    out['strictCommonInputRefundExample']=dict(independentStageBills=397,jointBill=297,
                                               maximumRefund=234,wrongIndependentDifference=63,
                                               actualMoves=111)
    original=first_binary_phase_maximum(40,1,(17,7,3,1))
    y,w,c,b,_,_=run(original['input'],original['word'])
    assert original['moves_maximum']==w==438
    assert original['first_move_maximum']==380 and original['suffix_move_maximum']==58
    assert original['comparisons_upper']==570 and c<=570 and y==tuple(range(40))
    out['paidFullOriginalWordExample']=dict(word=[2,17,7,3,1],moves=438,
                                           first=380,suffix=58,comparisonsUpper=570)
    unknown=0
    for z in (trajectory_profile(100,(9,3,1),max_work=2),signed_history_maximum(100,(9,3,1),max_size=2),
              lifted_signed_history_maximum(100,2,(9,3,1),max_work=2),
              first_binary_phase_maximum(100,2,(9,3,1),max_size=2),
              intrinsic_signed_support(1001,(9,3,1),max_radius=2)):
        assert z['status']=='UNKNOWN' and z.get('maximum') is None and z.get('input') is None;unknown+=1
    invalid=0
    for fn in (lambda:nearest_odd(2,4),lambda:signed_history_maximum(10,(10,1)),
               lambda:signed_history_maximum(10,(3,1),((3,1,1),)),
               lambda:proof_frame_refund(2,9,2),lambda:lifted_signed_history_maximum(10,4,(3,1))):
        try:fn()
        except ValueError:invalid+=1
        else:raise AssertionError('invalid binary signed input accepted')
    out.update(unknownWithoutPartialMaximum=unknown,invalidInputsRejected=invalid)
    Path('scratch-root-binary-signed-energy-profile-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps(out),flush=True)


def _edge_prefix(e,word):
    for g in word:e=edge_step(e,g)[0]
    return e


if __name__=='__main__':main()
