"""New526 joint interval extrema, capped-simplex minima and growing family.

Writes only its new audit; registered mutating verifiers are never run.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
from math import gcd
import json
from scratch_root_joint_queue_interval_envelope import (
    joint_edge_intervals,uniform_cap_defect,joint_queue_energy_bound,
    symmetric_three_generator_family,
)
from scratch_root_coprime_pair_cubic_energy import pair_edge_certificate,pair_energy_price
from scratch_root_rank_block_cycle_envelope import graph_at_modulus,intrinsic_cycle_certificate
from scratch_root_deterministic_rank_state_cooling import held_profile
from scratch_root_uniform_annealed_word_constructor import ordinary_word


def compositions(total,parts):
    if parts==1:yield (total,);return
    for first in range(total+1):
        for rest in compositions(total-first,parts-1):yield (first,)+rest


def product_cost(u,q,r):
    # u is in increasing t-coordinate order; independent direct quadratic.
    return F(sum(u[i]*u[j]*(j-i)*((r-1)*q-r*(j-i))
                 for i in range(q) for j in range(i+1,q)),2*(r-2))


def main():
    rng=Random(526);audit=dict(status='passed',scope='finite checks; all-size proof is note526')
    caps=brute_profiles=partial_cases=0
    for q in range(2,7):
        for r in range(q+1,2*q+2):
            if gcd(q,r)!=1:continue
            profiles=list(compositions(r-1,q))
            costs=[product_cost(u,q,r) for u in profiles]
            for cap in range((r-2)//q+1,r):
                exact=min(c for u,c in zip(profiles,costs) if max(u)<=cap)
                result=uniform_cap_defect(q,r,cap)
                assert result['status']=='EXACT_CAPPED_SIMPLEX_DEFECT'
                assert result['defect']==exact
                assert product_cost(result['mass_profile_in_t_order'],q,r)==exact
                caps+=1;brute_profiles+=sum(max(u)<=cap for u in profiles)
                partial_cases+=(r-1)%cap!=0
    audit.update(independentExactUniformCapMinima=caps,
                 independentlyEnumeratedCappedMassProfiles=brute_profiles,
                 nonzeroPartialMassCapCases=partial_cases)

    cases=[(3,4,(5,)),(3,5,(7,)),(4,5,(7,)),(4,9,(6,)),(5,6,(7,)),
           (5,7,(9,)),(6,7,(8,9)),(6,11,(13,)),(4,5,(1,)),(6,25,(10,15))]
    edges=extrema=witnesses=prices=0;rows=[]
    for q,r,extra in cases:
        info=joint_edge_intervals(q,r,extra)
        assert info['status']=='EXACT_JOINT_EDGE_INTERVALS'
        graph=graph_at_modulus((q,r)+extra,objective='energy',modulus=q,
                               max_states=5000,max_work=30000000)
        assert graph['status']=='exact'
        observed_min=[None]*q;observed_max=[None]*q
        bound=joint_queue_energy_bound(q,r,extra)
        assert bound['status']=='PROVED_JOINT_QUEUE_ENERGY_UPPER'
        for u,v,residue,m in graph['edges']:
            edge=pair_edge_certificate(graph['states'][u],residue,r)
            z=edge['queues']
            assert all(a<=x<=b for x,a,b in zip(z,info['lower'],info['upper']))
            assert edge['slack']>=bound['defect_lower']
            for j,x in enumerate(z):
                observed_min[j]=x if observed_min[j] is None else min(observed_min[j],x)
                observed_max[j]=x if observed_max[j] is None else max(observed_max[j],x)
            edges+=1
        assert tuple(observed_min)==info['lower'] and tuple(observed_max)==info['upper']
        extrema+=2*q
        # Exact integer distance potentials provide literal extremizers for
        # every claimed one-coordinate endpoint, without graph enumeration.
        D=info['difference_closure']
        for j in range(q):
            prev=(j-1)*r%q;cur=j*r%q
            for root,expected in ((cur,info['upper'][j]),(prev,info['lower'][j])):
                a=D[root];least=min(a);a=tuple(v-least for v in a)
                raw=tuple(v+int(s==0) for s,v in enumerate(a))
                assert held_profile(a,(q,r)+extra) and held_profile(raw,(q,r)+extra)
                actual=pair_edge_certificate(a,0,r)
                assert actual['queues'][j]==expected;witnesses+=1
        cert=intrinsic_cycle_certificate(graph,max_cycle_work=50000000,max_cells=5000000)
        assert cert['status']=='exact'
        true=2*F(cert['mean']);assert true<=bound['energy_upper'];prices+=1
        rows.append(dict(generators=(q,r)+extra,trueEnergyPrice=str(true),
                         polynomialUpper=str(bound['energy_upper']),rawCubicUpper=str(bound['cubic_relaxation_upper']),
                         oldGreenUpper=str(bound['old_green_upper']),maxQueueCap=max(info['upper'])))
    audit.update(actualJointRankEdges=edges,exactJointIntervalEndpoints=extrema,
                 independentIntegerDistanceExtremizers=witnesses,independentExactCyclePriceComparisons=prices,
                 jointPriceRows=rows)

    ordinary=paid=0
    for q,r,extra in cases[:8]:
        gens=(q,r)+extra;bound=joint_queue_energy_bound(q,r,extra)
        for n in range(1,9):
            for x in permutations(range(n)):
                if not all(x[i]<x[i+g] for g in gens for i in range(n-g)):continue
                Q=sum((i-v)**2 for i,v in enumerate(x))
                assert Q<=n*bound['energy_upper'];ordinary+=1
        for n in (9,17,32,65):
            x=tuple(rng.sample(range(n),n));P=tuple(g for g in sorted(set(gens),reverse=True) if g<n)
            y,PW,PC,PB=ordinary_word(x,P)
            Q=sum((i-v)**2 for i,v in enumerate(y));assert Q<=n*bound['energy_upper']
            suffix=(3,2,1);z,W,C,B=ordinary_word(y,suffix)
            assert ordinary_word(x,P+suffix)==(z,PW+W,PC+C,PB+B)
            assert z==tuple(range(n));paid+=1
    audit.update(exhaustiveOrdinaryJointEnergyInputs=ordinary,actualPaidPrefixSuffixHistories=paid)

    family=analytic=huge=0;familyrows=[]
    for q in range(4,81,4):
        r=2*q-1
        result=joint_queue_energy_bound(q,r,(2*q+1,))
        cheap=symmetric_three_generator_family(q)
        assert result['status']=='PROVED_JOINT_QUEUE_ENERGY_UPPER'
        assert max(result['intervals']['upper'])==4
        assert result['cubic_relaxation_upper']<=cheap['rough_cubic_upper']
        assert result['old_green_upper']==cheap['old_green_upper']
        # Independent integer DP for the claimed explicit Apéry family.
        w=result['intervals']['apery']
        assert w==tuple(min(d*(2*q+1),(q-d)*(2*q-1)) for d in range(q))
        family+=1
        if q in (4,8,16,32,64,80):
            familyrows.append(dict(q=q,exactRelaxationUpper=str(result['cubic_relaxation_upper']),
                                   cheapUpper=str(cheap['energy_upper']),oldUpper=str(cheap['old_green_upper'])))
    for k in range(2,1002):
        q=4*k;new=symmetric_three_generator_family(q)
        assert new['rough_cubic_upper']<new['old_green_upper']
        # Exact degree-six polynomial sign certifies the improvement for q>=8.
        num=8*q**6-64*q**5+98*q**4-112*q**3+95*q*q-58*q+24
        assert num>0
        analytic+=1
    for exponent in (20,100,1000,10000):
        q=1<<exponent;f=symmetric_three_generator_family(q)
        assert f['energy_upper']<f['old_green_upper'];huge+=1
    audit.update(growingFamilyJointClosureChecks=family,exactAnalyticFamilyImprovementChecks=analytic,
                 hugeScalarFamilyPricesWithoutGraph=huge,growingFamilyRows=familyrows)

    unknown=0
    for result in (joint_edge_intervals(4,5,(7,),max_modulus=2),
                   joint_edge_intervals(4,5,(7,),max_work=1),
                   uniform_cap_defect(4,5,2,max_work=0),
                   joint_queue_energy_bound(4,5,(7,),max_work=1)):
        assert result['status']=='UNKNOWN';unknown+=1
    audit['actualUnknownBudgetBranches']=unknown
    invalid=0
    for q,r,cap in ((4,5,0),(4,9,1)):
        try:uniform_cap_defect(q,r,cap)
        except ValueError:invalid+=1
        else:raise AssertionError('infeasible cap accepted')
    audit['actualInfeasibleCapRejections']=invalid
    Path('scratch-root-joint-queue-interval-envelope-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
