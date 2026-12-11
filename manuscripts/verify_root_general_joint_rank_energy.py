"""Independent literal actual-key trajectories and signed joint maxima for539.

Writes only its NEW539 audit; no frozen registered audit is changed.
"""
from fractions import Fraction as F
from itertools import permutations,combinations
from pathlib import Path
from random import Random
import json
from scratch_root_general_joint_rank_energy import (
    marked_joint_trace,joint_rank_graph,finite_joint_maximum,powered_joint_maximum,
    intrinsic_joint_certificate,check_joint_dual,critical_joint_input,
    lifted_joint_maximum,
)
from scratch_root_binary_signed_energy_profile import signed_history_maximum
from scratch_root_binary_signed_energy_profile import abel_energy_terms


def local(x,d):
    n=len(x);disp=[None]*n;energy=F(0)
    for r in range(min(d,n)):
        vals=x[r::d];ranks={v:j for j,v in enumerate(sorted(vals))}
        for j,v in enumerate(vals):
            u=j-ranks[v];disp[v]=u;energy+=F(d*u*u,2)
    return energy,tuple(disp)


def literal(x,word):
    a=list(x);n=len(a);states=[tuple(a)];keyW=[];keyC=[]
    for g in word:
        w=[0]*n;c=[0]*n
        for i in range(g,n):
            key=a[i];j=i
            while j>=g:
                c[key]+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;w[key]+=1
            a[j]=key
        states.append(tuple(a));keyW.append(tuple(w));keyC.append(tuple(c))
    return states,keyW,keyC


def held(x,gens):return all(x[i]<x[i+g] for g in gens for i in range(len(x)-g))


def objective(x,word,terms,alpha=1,beta=0):
    states,w,c=literal(x,word)
    return (alpha*sum(map(sum,w))+beta*sum(map(sum,c))+
            sum((coef*local(states[t],d)[0] for t,d,coef in terms),F(0)))


def main():
    out=dict(status='passed');rng=Random(539)
    inputs=keys=terms_checked=padding=0
    # Every distinct ordinary input satisfying the retained orders; direct
    # array insertion and numeric-rank sorting, not LOW oracle calls.
    for gens in ((2,5),(3,4),(4,5),(3,5,7)):
        q=min(gens)
        for n in range(1,9):
            for x in permutations(range(n)):
                if not held(x,gens):continue
                word=(2,5,3,1,4)
                terms=tuple((t,d,F((-1)**(t+d),d+1)) for t in range(6)
                            for d in (1,2,3,4,7))
                states,ww,cc=literal(x,word);counts=[0]*q
                sites=[0]*n
                for p,v in enumerate(x):sites[v]=p
                all_local={(t,d):local(y,d)[1] for t,y in enumerate(states)
                           for d in (1,2,3,4,7)}
                for rank,p in enumerate(sites):
                    r=p%q
                    assert p==r+q*counts[r]
                    trace=marked_joint_trace(counts,r,word,terms,comparison_coefficient=F(2,3))
                    assert trace['stage_moves']==tuple(v[rank] for v in ww)
                    assert trace['stage_comparisons']==tuple(v[rank] for v in cc)
                    assert trace['positions']==tuple(y.index(rank) for y in states)
                    for t,energies in enumerate(trace['checkpoint_key_energies']):
                        for d,u,E in energies:
                            assert u==all_local[t,d][rank] and E==F(d*u*u,2)
                            terms_checked+=1
                    if keys%19==0:
                        normalized=tuple(a-min(counts) for a in counts)
                        ref=marked_joint_trace(normalized,r,word,terms)
                        for shift in (1,3,9):
                            shifted=marked_joint_trace(normalized,r,word,terms,shift=shift)
                            assert shifted['value']==ref['value']
                            assert shifted['checkpoint_key_energies']==ref['checkpoint_key_energies']
                            assert shifted['positions']==tuple(z+shift*q for z in ref['positions'])
                            padding+=1
                    counts[r]+=1;keys+=1
                inputs+=1
    out.update(ordinaryRetainedInputs=inputs,actualNamedKeyHistories=keys,
               actualLocalRankEnergyChecks=terms_checked,arbitraryFrameOrderedPaddingChecks=padding)
    print(json.dumps(dict(stage='literal ranks and no-LCM padding passed',inputs=inputs,keys=keys)),flush=True)

    graph_cases=finite_cases=attainers=powered=cycle_sources=modulus_checks=duals=0
    max_table=[]
    configurations=[
        ((3,4),(2,1),((0,2,F(1)),(1,3,F(-1,2))),F(1),F(0)),
        ((2,5),(3,1),((0,1,F(-1)),(1,3,F(2))),F(1),F(0)),
        ((4,5),(3,2,1),((0,3,F(-1,3)),(1,2,F(1,2)),(2,5,F(-2))),F(3,2),F(0)),
        ((3,4),(2,1,5),((0,2,F(1)),(2,4,F(-1,2))),F(2,3),F(-1,2)),
        ((2,5),(3,1),((0,3,F(-1,2)),(1,2,F(1,3))),F(-1),F(2)),
    ]
    for gens,word,terms,alpha,beta in configurations:
        graph=joint_rank_graph(gens,word,terms,move_coefficient=alpha,comparison_coefficient=beta)
        assert graph['status']=='exact';graph_cases+=1
        cert=intrinsic_joint_certificate(graph)
        if not beta:
            assert cert['status']=='EXACT_GENERAL_INTRINSIC_JOINT_SUPPORT'
            for n in (1,7,100,1000003):
                assert check_joint_dual(graph,n,cert['density'],cert['potential'])['upper']==n*cert['density']
                duals+=1
            for repeats in (1,3,20):
                source=critical_joint_input(graph,cert,repeats)
                x=source['input'];assert held(x,gens)
                J=objective(x,word,terms,alpha,beta)
                assert J==source['value']==source['n']*cert['density']-source['density_loss']
                cycle_sources+=1
        else:assert cert['status']=='NOT_APPLICABLE'
        for n in range(1,9):
            exact=finite_joint_maximum(graph,n);x=exact['input'];assert held(x,gens)
            literal_max=max(objective(y,word,terms,alpha,beta) for y in permutations(range(n)) if held(y,gens))
            assert exact['maximum']==literal_max==objective(x,word,terms,alpha,beta)
            finite_cases+=1;attainers+=1
            if len(graph['states'])<50:
                power=powered_joint_maximum(graph,n,max_operations=20000000)
                assert power['maximum']==literal_max;powered+=1
            if not beta:assert literal_max<=n*cert['density']
        max_table.append(dict(gens=gens,word=word,states=len(graph['states']),
                              frames=sorted(set(d for t,d,a in terms)),
                              maxN8=str(exact['maximum']),density=None if beta else str(cert['density'])))
        # Different TRUE held modulus, but deliberately arbitrary nondividing frames.
        alt=next(q for q in range(min(gens)+1,8) if held(tuple(range(q+1)),gens)
                 and any(q%g==0 for g in gens))
        other=joint_rank_graph(gens,word,terms,move_coefficient=alpha,comparison_coefficient=beta,
                              modulus=alt,max_states=5000,max_work=30000000)
        assert other['status']=='exact'
        for n in (3,6,9,15):
            assert finite_joint_maximum(graph,n)['maximum']==finite_joint_maximum(other,n)['maximum']
            modulus_checks+=1
        if not beta:
            other_cert=intrinsic_joint_certificate(other,max_cycle_work=30000000)
            assert other_cert['density']==cert['density'];modulus_checks+=1
    out.update(exactJointGraphs=graph_cases,exhaustiveAllInputSignedMaxima=finite_cases,
               literalOrdinaryAttainers=attainers,independentMaxPlusPowers=powered,
               paidCriticalCycleOrdinarySources=cycle_sources,alternateHeldModulusChecks=modulus_checks,
               endpointFreeAllNJointDuals=duals,calibration=max_table)
    print(json.dumps(dict(stage='finite joint maxima and intrinsic cycles passed',cases=finite_cases)),flush=True)

    binary=0
    for odd in (3,5,9):
        for word in ((3,1),(5,3,1),(9,5,3,1)):
            terms=((0,1,F(-1,3)),(1,3,F(2)),(len(word),2,F(-5)))
            graph=joint_rank_graph((2,odd),word,terms)
            for n in range(max(word)+1,25):
                a=finite_joint_maximum(graph,n)['maximum']
                b=signed_history_maximum(n,word,terms,held_odd=odd)
                assert b['status'].startswith('EXACT')
                assert a==b['maximum'];binary+=1
    out['independentBinaryProfileJointCrosschecks']=binary

    lifts=physical_maxima=0
    for scale in (1,2,3,5):
        for n in (1,5,8,13,24):
            word=(2,1);terms=((0,2,F(1,3)),(1,3,F(-1,2)))
            lifted=lifted_joint_maximum(n,scale,(3,4),word,terms,comparison_coefficient=F(2,3))
            x=lifted['input'];physical_word=tuple(scale*g for g in word)
            physical_terms=tuple((t,scale*d,a) for t,d,a in terms)
            assert held(x,(scale*3,scale*4))
            assert lifted['maximum']==objective(x,physical_word,physical_terms,beta=F(2,3))
            lifts+=1
    for scale,n in ((2,6),(2,7),(3,7)):
        word=(2,1);terms=((0,2,F(1,3)),(1,3,F(-1,2)))
        result=lifted_joint_maximum(n,scale,(3,4),word,terms,comparison_coefficient=F(2,3))
        physical_word=tuple(scale*g for g in word);physical_terms=tuple((t,scale*d,a) for t,d,a in terms)
        maximum=max(objective(x,physical_word,physical_terms,beta=F(2,3))
                    for x in permutations(range(n)) if held(x,(scale*3,scale*4)))
        assert maximum==result['maximum'];physical_maxima+=1
    out.update(unequalDivisorChainSameInputAttainers=lifts,exhaustivePhysicalJointMaxima=physical_maxima)

    # A genuine q3 entry with a nondividing proof frame2; the cancellation
    # is calculated on the SAME edge/path, not by subtracting separate maxima.
    gens=(3,5);word=(4,2,1);terms=abel_energy_terms(word,(2,1,1));n=20
    stage=[]
    for t in range(3):
        graph=joint_rank_graph(gens,word,terms[2*t:2*t+2],move_coefficient=0)
        stage.append(finite_joint_maximum(graph,n)['maximum'])
    exacts=[];densities=[]
    for alpha,tt in ((1,()),(0,terms),(-1,terms)):
        graph=joint_rank_graph(gens,word,tt,move_coefficient=alpha)
        result=finite_joint_maximum(graph,n);cert=intrinsic_joint_certificate(graph)
        assert result['maximum']==objective(result['input'],word,tt,alpha)
        exacts.append(result['maximum']);densities.append(cert['density'])
    assert stage==[12,12,10] and exacts==[19,19,6] and densities==[1,1,F(1,3)]
    out['nonbinarySameInputRefundCalibration']=dict(n=n,retained=gens,word=word,proofFrames=(2,1,1),
        independentStageBillSum=int(sum(stage)),jointBill=19,maximumRefund=6,
        wrongIndependentDifference=13,actualMoves=19,intrinsicDensities=list(map(str,densities)))
    ref=joint_rank_graph((3,4),(2,1),((0,2,F(1)),))
    cert=intrinsic_joint_certificate(ref)
    assert check_joint_dual(ref,10,-1,cert['potential'])['status']=='REJECTED'
    assert check_joint_dual(ref,10,cert['density'],())['status']=='REJECTED'
    assert check_joint_dual(ref,10,0,(F(0),)*len(ref['states']))['status']=='REJECTED'
    unknowns=[joint_rank_graph((3,4),(2,1),max_states=1),
              joint_rank_graph((3,4),(2,1),max_work=1),
              marked_joint_trace((0,2,1),0,(2,1),max_window=1),
              finite_joint_maximum(ref,100,max_work=1),
              powered_joint_maximum(ref,100,max_operations=1),
              intrinsic_joint_certificate(ref,max_cycle_work=1),
              critical_joint_input(ref,cert,100,max_size=1),
              lifted_joint_maximum(100,2,(3,4),(2,1),max_size=1)]
    assert all(a['status']=='UNKNOWN' for a in unknowns)
    out.update(rejectedFalseDuals=3,resourceUnknowns=len(unknowns))
    Path('scratch-root-general-joint-rank-energy-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out),flush=True)


if __name__=='__main__':main()
