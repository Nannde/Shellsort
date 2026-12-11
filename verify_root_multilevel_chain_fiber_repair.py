"""Independent progress trajectories / Cartesian CSP / forest-cycle exact DP."""
from itertools import permutations,product
from math import prod,gcd
from pathlib import Path
from random import Random
import json
from scratch_root_multilevel_chain_fiber_repair import (
    build,compatible,feasible_levels,evaluate,graph_components,exact,sandwich_family)
from scratch_root_stopped_coupled_fiber_repair import repair as prefix_repair
from scratch_root_chain_choice_fiber_cut import (
    instance as binary_instance,exact_choice,feasible_mask,doubled_cut_choice)
from scratch_root_retained_fiber_excess_transport import retained_fiber


def literal(x,g):
    a=list(x);W=C=B=0
    for i in range(g,len(a)):
        v=a[i];j=i;B+=1
        while j>=g:
            C+=1
            if a[j-g]<v:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=v
    return tuple(a),W,C,B


def inv(x):return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def held(x,S):return all(x[i]<x[i+s] for s in S for i in range(len(x)-s))


def dist(x,y):
    return sum((x[i]-x[j])*(y[i]-y[j])<0 for i in range(len(x)) for j in range(i+1,len(x)))


def independent_states(x,y,g,r):
    a=list(x[r::g]);b=list(y[r::g]);states=[(tuple(a),tuple(b),0,0,0)]
    E=R=0
    for i in range(1,len(a)):
        j=i
        while j and a[j-1]>a[j]:
            E+=a[j-1]-a[j]-1;R+=j==1
            a[j-1],a[j]=a[j],a[j-1];b[j-1],b[j]=b[j],b[j-1];j-=1
            states.append((tuple(a),tuple(b),len(states),E,R))
    return states


def actual_reference(p,levels):
    a=list(p['canonical'])
    for r,k in enumerate(levels):a[r::p['g']]=p['chains'][r][k]['reference']
    return tuple(a)


def main():
    rng=Random(51320261016)
    count=dict(independentChainCheckpoints=0,allLevelFeasibilityEquivalences=0,
               feasibleOrdinaryReferenceReplays=0,exactProgressOptima=0,
               exactKernelIntervals=0,nonoptimalFiberCandidates=0,
               prefixCertificateContainments=0,binaryChoiceContainments=0,
               disconnectedGcdDecompositions=0,forestMessageOptima=0,
               pathCycleOptima=0,generalGraphBoundedOptima=0,
               singleOldGapPolynomialCases=0,actualOldPrefixHistories=0,
               historySelectedWeightLedgers=0,unknownTraceBudgets=0,
               unknownForestWorkBudgets=0,unknownCyclicBudgets=0,
               strictDominationsOfBoth=0,unaryProgressExclusions=0)
    for n in range(2,9):
        P=tuple(permutations(range(n)))
        sets=[(),(2,),(n-1,),tuple(sorted({2,n-1})),tuple(sorted({3,n-2}))]
        sets=[tuple(s for s in S if 1<=s<n) for S in sets]
        for S in dict.fromkeys(sets):
            valid=[x for x in P if held(x,S)]
            for g in range(1,n+2):
                for _ in range(4):
                    x=rng.choice(valid);z=literal(rng.choice(valid),g)[0]
                    for a,b,lam in ((1,0,1),(0,1,1),(1,1,2),(2,3,7)):
                        p=build(x,z,g,S,a,b,lam);assert p['status']=='MULTILEVEL_CHAIN_INSTANCE'
                        for r,chain in enumerate(p['chains']):
                            independent=independent_states(x,p['canonical'],g,r)
                            assert len(independent)==len(chain)
                            for state,(X,Y,W,H,R) in zip(chain,independent):
                                assert (state['source'],state['reference'],state['W'],state['H'],state['R'])==(X,Y,W,H,R)
                                assert state['cost']==2*lam*H+(lam-a-b)*W+b*R
                                count['independentChainCheckpoints']+=1
                        best=None
                        for levels in product(*(range(len(c)) for c in p['chains'])):
                            Y=actual_reference(p,levels);ok=held(Y,S)
                            assert ok==feasible_levels(p,levels)
                            count['allLevelFeasibilityEquivalences']+=1
                            if ok:
                                v=evaluate(p,levels);yy,wy,cy,B=literal(Y,g);u,w,c,_=literal(x,g)
                                assert yy==z and v['candidate_value']==a*wy+b*cy+lam*dist(x,Y)
                                assert v['baseline']==a*w+b*c+lam*dist(u,z)
                                assert 0<=v['candidate_correction']<=v['selected_weight']
                                best=v['selected_weight'] if best is None else min(best,v['selected_weight'])
                                count['feasibleOrdinaryReferenceReplays']+=1
                            else:
                                count['unaryProgressExclusions']+=any(k not in p['domains'][r] for r,k in enumerate(levels))
                        found=exact(p);assert found['status']=='EXACT_MULTILEVEL_WEIGHT_OPTIMUM' and found['value']==best
                        count['exactProgressOptima']+=1
                        count['forestMessageOptima']+=found['method']=='exact forest message DP'
                        count['pathCycleOptima']+=found['method']=='exact independent path/cycle DP'
                        count['generalGraphBoundedOptima']+=found['method']=='bounded full joint enumeration'
                        old=retained_fiber(x,z,g,S,a,b,lam)
                        assert old['baseline']<=old['value']<=found['candidate_value']
                        count['exactKernelIntervals']+=1
                        count['nonoptimalFiberCandidates']+=found['candidate_value']>old['value']
                        prefix=prefix_repair(x,z,g,S,a,b,lam)
                        levels=[0]*len(p['chains'])
                        for event in prefix['trace']:levels[event['left']%g]+=1
                        assert feasible_levels(p,levels)
                        assert evaluate(p,levels)['selected_weight']==prefix['selective_upper']
                        assert best<=prefix['selective_upper'];count['prefixCertificateContainments']+=1
                        binary=binary_instance(x,z,g,S,a,b,lam);choice=exact_choice(binary)
                        assert best<=choice['value']
                        for mask in range(1<<len(p['chains'])):
                            levels=tuple(len(c)-1 if mask>>r&1 else 0 for r,c in enumerate(p['chains']))
                            assert feasible_levels(p,levels)==feasible_mask(binary,mask)
                            if feasible_mask(binary,mask):
                                assert evaluate(p,levels)['selected_weight']==sum(binary['weights'][r] for r in range(len(p['chains'])) if mask>>r&1)
                                count['binaryChoiceContainments']+=1
                        adj,components,forest=graph_components(p)
                        if len(components)>1:
                            # Independently minimize each component with the
                            # SAME source / target. No separate rank maxima.
                            total=0
                            for C in components:
                                v=None
                                for candidate in product(*(p['domains'][r] for r in C)):
                                    levels=dict(zip(C,candidate))
                                    if all(compatible(p,r,levels[r],t,levels[t])
                                           for r,t in p['edges'] if r in C):
                                        cost=sum(p['chains'][r][levels[r]]['cost'] for r in C)
                                        v=cost if v is None else min(v,cost)
                                assert v is not None;total+=v
                            assert total==best;count['disconnectedGcdDecompositions']+=1
    # One old gap gives a subgraph of a cyclic residue shift for all n/g/s,
    # so degree<=2 and no general exponential search is needed.
    for n in (12,19,29,43,65):
        for _ in range(14):
            s=rng.randrange(2,n);g=rng.randrange(2,n)
            x=literal(tuple(rng.sample(range(n),n)),s)[0]
            z=literal(literal(tuple(rng.sample(range(n),n)),s)[0],g)[0]
            p=build(x,z,g,(s,));adj,components,forest=graph_components(p)
            assert max(map(len,adj))<=2
            found=exact(p,work_limit=8000000)
            assert found['status']=='EXACT_MULTILEVEL_WEIGHT_OPTIMUM'
            assert 'enumeration' not in found['method']
            assert held(found['reference'],(s,)) and literal(found['reference'],g)[0]==z
            count['singleOldGapPolynomialCases']+=1
    for n in range(8,19):
        for _ in range(3):
            x=tuple(rng.sample(range(n),n));S=();Q=tuple(rng.randrange(1,n) for _ in range(5))+(1,)
            actual=optweight=prefixweight=chainweight=0
            for g in Q:
                z=tuple(rng.sample(range(n),n))
                for s in S:z=literal(z,s)[0]
                z=literal(z,g)[0]
                p=build(x,z,g,S);v=exact(p)
                assert v['status']=='EXACT_MULTILEVEL_WEIGHT_OPTIMUM'
                actual+=v['candidate_correction'];optweight+=v['value']
                prefixweight+=prefix_repair(x,z,g,S)['selective_upper']
                chainweight+=exact_choice(binary_instance(x,z,g,S))['value']
                x=literal(x,g)[0];S=tuple(dict.fromkeys(S+(g,)))
                assert held(x,S)
            assert actual<=optweight<=min(prefixweight,chainweight)
            count['actualOldPrefixHistories']+=1;count['historySelectedWeightLedgers']+=1
    fixtures=[]
    for m in (2,4,8,16,32):
        x,z=sandwich_family(m);p=build(x,z,4,(6,),trace_limit=2000000)
        assert p['status']=='MULTILEVEL_CHAIN_INSTANCE'
        witness=evaluate(p,(0,0,0,1));binary=exact_choice(binary_instance(x,z,4,(6,)))
        prefix=prefix_repair(x,z,4,(6,))
        assert witness['selected_weight']==witness['candidate_correction']==2
        assert witness['selected_moves']==witness['selected_rank_excess']==1
        assert witness['selected_record_drop']==0
        if m<=16:
            v=exact(p,work_limit=30000000)
            assert v['status']=='EXACT_MULTILEVEL_WEIGHT_OPTIMUM' and v['value']==2
        if m>=8:
            assert 32*(binary['value']-2)>=m**3 and 32*(prefix['selective_upper']-2)>=m**3
        count['strictDominationsOfBoth']+=2<min(binary['value'],prefix['selective_upper'])
        fixtures.append(dict(payloadRows=m,n=len(x),newWeight=2,
                             old511Weight=prefix['selective_upper'],old512ExactWeight=binary['value'],
                             forestOptimumVerified=m<=16,interactionEdges=list(p['edges'])))
    x,z=sandwich_family(8)
    unknown=build(x,z,4,(6,),trace_limit=1)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['reference'] is None
    count['unknownTraceBudgets']+=1
    unknown=exact(build(x,z,4,(6,)),work_limit=1)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['reference'] is None
    count['unknownForestWorkBudgets']+=1
    x=(0,2,1,6,4,3,7,8,5,11,9,10);z=(2,1,0,4,5,3,8,7,6,11,10,9)
    p=build(x,z,5,(3,4));unknown=exact(p,enumeration_limit=1)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['reference'] is None
    count['unknownCyclicBudgets']+=1
    assert count['pathCycleOptima'] and count['generalGraphBoundedOptima']
    assert count['nonoptimalFiberCandidates'] and count['strictDominationsOfBoth']
    data=dict(status='passed',**count,sandwichPayloadFamily=fixtures,
              scope='exact independent-progress certificate; one-old-gap polynomial solver; global asymptotic budget open')
    Path('scratch-root-multilevel-chain-fiber-repair-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
