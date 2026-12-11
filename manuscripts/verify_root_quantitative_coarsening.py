"""Independent new534 quantitative coarsening and whole-word proof audit."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json
from scratch_root_quantitative_coarsening import (
    coarsening_factor,positive_coarsening_remainder,absorption_switch_bound,
    joint_crt_frame_word_bound,pratt_joint_template_bound,
)
from scratch_root_nested_atom_rank_transport import universal_atom_caps
from scratch_root_held_anchor_energy_switch import retained_frame_word_bound,maximum_sorted_Q
from scratch_root_crt_tensor_rank_budget import tensor_rank_budget


def state(x,d):
    Q=0;ranks=[0]*len(x)
    for r in range(min(d,len(x))):
        sites=list(range(r,len(x),d));rr={v:j for j,v in enumerate(sorted(x[i] for i in sites))}
        for j,i in enumerate(sites):ranks[i]=rr[x[i]];Q+=(j-ranks[i])**2
    return F(d*Q,2),ranks


def run(x,word):
    x=list(x);W=C=B=0
    for g in word:
        for outer in range(g,len(x)):
            B+=1;key=x[outer];j=outer
            while j>=g:
                C+=1
                if x[j-g]<key:break
                x[j]=x[j-g];j-=g;W+=1
            x[j]=key
    return tuple(x),W,C,B


def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))


def pratt_word(n):
    gaps=set();b=1
    while b<n:
        g=b
        while g<n:gaps.add(g);g*=2
        b*=3
    return tuple(sorted(gaps,reverse=True))


def main():
    rng=Random(534);out=dict(status='passed')
    inputs=inequalities=remainder_checks=foreign_checks=0
    for n in range(1,8):
        for x in permutations(range(n)):
            cache={d:state(x,d) for d in range(1,n+2)}
            for d in range(1,n+2):
                for e in range(1,d+1):
                    if d%e:continue
                    k=coarsening_factor(d//e)
                    actual=cache[e][0]-k*cache[d][0]
                    assert actual>=0;inequalities+=1
                    if n<=5:
                        cert=positive_coarsening_remainder(x,e,d)
                        assert cert['status']=='EXACT_POSITIVE_QUANTITATIVE_COARSENING'
                        assert cert['remainder']==actual
                        assert actual==cert['orthogonal_term']+cert['foreign_linear']+cert['foreign_square']+cert['zero_local_term']
                        count=0
                        for i in range(n):
                            for j in range(i+1,n):
                                if (j-i)%d or x[i]<x[j]:continue
                                count+=(cache[e][1][i]-cache[e][1][j])-(cache[d][1][i]-cache[d][1][j])
                        assert count==cert['foreign_rank_count']>=0
                        remainder_checks+=1;foreign_checks+=1
            inputs+=1
    out.update(exhaustiveOrdinaryInputs=inputs,allQuantitativeCoarseningInequalities=inequalities,
               exactPositiveVectorRemainders=remainder_checks,independentForeignRankCounts=foreign_checks)
    random_remainders=0
    for n in (8,12,20,31):
        for _ in range(40):
            x=list(range(n));rng.shuffle(x)
            e=rng.randrange(1,n+1);m=rng.randrange(1,8);d=e*m
            cert=positive_coarsening_remainder(x,e,d)
            assert cert['remainder']==state(x,e)[0]-coarsening_factor(m)*state(x,d)[0]
            random_remainders+=1
    out['variedFiniteNonmultipleVectorRemainders']=random_remainders

    switches=zero_charge=0
    for n in range(1,7):
        for x in permutations(range(n)):
            values={d:state(x,d)[0] for d in range(1,n+2)}
            assert F(values.get(3,0),3)-F(values[1],4)<=0
            zero_charge+=1
            for _ in range(8):
                e=rng.randrange(1,n+2);f=rng.randrange(1,n+2)
                aa=F(rng.randrange(1,8),rng.randrange(1,9));bb=F(rng.randrange(1,8),rng.randrange(1,9))
                from math import lcm
                z=lcm(e,f)
                cf=universal_atom_caps(n,f)['energy'];cz=universal_atom_caps(n,z)['energy']
                bound=absorption_switch_bound(aa,bb,e,f,cf,cz,n)
                actual=bb*values[f]-aa*values[e]
                old=min(bb*cf,max(F(0),bb-aa)*cz+bb*(cf-cz))
                assert actual<=bound<=old
                switches+=1
    out.update(exactOldNegativeReserveAbsorptionChecks=switches,
               uniformFourToThreeZeroChargeChecks=zero_charge)
    # The strengthened positive gap is not a monotone reserve clock.
    x=(1,2,0);y=run(x,(2,))[0];k=coarsening_factor(2)
    assert state(x,1)[0]-k*state(x,2)[0]==F(3,4)
    assert state(y,1)[0]-k*state(y,2)[0]==1
    out['strongRemainderNotMonotoneCalibration']=1

    propagation=nondivisor=0
    for n in range(1,7):
        for x in permutations(range(n)):
            for q in range(1,n+2):
                if not held(x,q):continue
                for d in range(1,n+2):
                    assert state(x,d)[0]<=F(maximum_sorted_Q(n,q),2)/coarsening_factor(d)
                    propagation+=1;nondivisor+=q%d!=0
    out.update(allFrameAnchorPropagationChecks=propagation,
               nondivisorAnchorPropagationChecks=nondivisor)

    words=histories=crt_seen=0
    for n in range(2,22):
        for _ in range(12):
            word=tuple(rng.randrange(1,n) for _ in range(rng.randrange(1,7)))
            proof=joint_crt_frame_word_bound(n,word)
            old=retained_frame_word_bound(n,word)
            assert proof['status']=='PROVED_JOINT_CRT_ABSORPTION_WORD_BOUND'
            assert proof['raw_frame_upper']<=old['raw_frame_upper']
            assert proof['retained_pass_upper']<=old['retained_pass_upper']
            assert proof['moves_upper']<=old['moves_upper']
            crt_seen+=proof['global_template_hits']+proof['local_template_hits']
            for _ in range(4):
                x=list(range(n));rng.shuffle(x)
                y,W,C,B=run(x,word)
                assert W<=proof['moves_upper'] and C<=proof['comparisons_upper']
                assert B==proof['scans'] and W+C+B<=proof['total_upper']
                histories+=1
            words+=1
    empty=joint_crt_frame_word_bound(1,())
    assert empty['moves_upper']==empty['total_upper']==0
    out.update(fixedWordJointCertificates=words,independentActualWordHistories=histories,
               detectedHeldCRTTemplateOccurrences=crt_seen)
    strict=joint_crt_frame_word_bound(40,(12,18,16,6,9,8,3,2,1))
    noCRT=joint_crt_frame_word_bound(40,(12,18,16,6,9,8,3,2,1),templates=())
    old=retained_frame_word_bound(40,(12,18,16,6,9,8,3,2,1))
    assert strict['moves_upper']==265<noCRT['moves_upper']==468<old['moves_upper']==605
    assert strict['raw_frame_upper']==535<old['raw_frame_upper']
    out['strictFiniteJointTemplateExample']=dict(joint=265,noCRT=468,previous=605)
    crt_interface=0
    for ms in [(2,3),(3,4),(2,5)]:
        data=tensor_rank_budget(ms)
        for n in (17,31,65):
            x=list(range(n));rng.shuffle(x)
            prefix=tuple(g for g in data['generators'] if g<n)
            y,W,C,B=run(x,prefix)
            for d in range(1,min(n,10)):
                assert state(y,d)[0]<=F(n,2)*data['energy_density_upper']/coarsening_factor(d)
                crt_interface+=1
    out['actualPaidCRTAllFrameInterfaces']=crt_interface

    pratt_sizes=0
    for n in range(1,101):
        word=pratt_word(n);cert=pratt_joint_template_bound(n)
        assert cert['pass_count']==len(word) and cert['gap_sum']==sum(word)
        assert cert['scans']==sum(n-g for g in word)
        proof=joint_crt_frame_word_bound(n,word)
        assert proof['retained_pass_upper']<=cert['moves_upper']
        for _ in range(3):
            x=list(range(n));rng.shuffle(x)
            y,W,C,B=run(x,word)
            assert y==tuple(range(n)) and W<=cert['moves_upper'] and C<=cert['comparisons_upper']
            assert W+C+B<=cert['total_upper']
        pratt_sizes+=1
    out['allPaidPrattTemplateSizes']=pratt_sizes
    huge=0
    for exponent in (100,1000,10000):
        cert=pratt_joint_template_bound(2**exponent+1)
        assert cert['status']=='PROVED_ALL_N_PRATT_JOINT_TEMPLATE'
        assert cert['total_upper']<=3*(2**exponent+1)*cert['pass_count']
        huge+=1
    out['hugeAnalyticPrattTemplateCases']=huge
    unknowns=[positive_coarsening_remainder(tuple(range(10)),1,2,max_size=3),
              joint_crt_frame_word_bound(50,(7,3,1),max_size=3),
              joint_crt_frame_word_bound(50,(7,3,1),max_work=1),
              pratt_joint_template_bound(100,max_towers=0)]
    assert all(u['status']=='UNKNOWN' and u.get('moves_upper') is None and u.get('remainder') is None for u in unknowns)
    out['unknownNoPartialProofs']=len(unknowns)
    rejects=0
    for thunk in [lambda:coarsening_factor(0),lambda:positive_coarsening_remainder((1,0),2,3),
                  lambda:joint_crt_frame_word_bound(5,(5,)),lambda:joint_crt_frame_word_bound(5,(2,),templates=((2,4),))]:
        try:thunk()
        except ValueError:rejects+=1
    assert rejects==4
    out['invalidClaimsRejected']=rejects
    Path('scratch-root-quantitative-coarsening-audit.json').write_text(
        json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(out,ensure_ascii=False))


if __name__=='__main__':main()
