"""New527 true bounded-queue cycles, finite ordinary sources and scalar bounds.

Writes only the new audit; registered mutating drivers never run.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json
from scratch_root_bounded_queue_three_generator_energy import (
    scalar_energy_sandwich,packed_rank_cycle,finite_packed_source,
    symmetric_closed_cycle_density,
)
from scratch_root_coprime_pair_cubic_energy import queue_state,pair_energy_price
from scratch_root_joint_queue_interval_envelope import uniform_cap_defect
from scratch_root_rank_block_cycle_envelope import graph_at_modulus,intrinsic_cycle_certificate
from scratch_root_uniform_annealed_word_constructor import ordinary_word


def bounded_compositions(total,parts,cap):
    if parts==1:
        if 0<=total<=cap:yield (total,)
        return
    for v in range(max(0,total-(parts-1)*cap),min(total,cap)+1):
        for rest in bounded_compositions(total-v,parts-1,cap):yield (v,)+rest


def literal_moment(counts):
    q=len(counts);B={s+q*j for s,c in enumerate(counts) for j in range(c)}
    return sum(B)-len(B)*(len(B)-1)//2


def main():
    rng=Random(527);audit=dict(status='passed',scope='finite checks; all-size proof is note527')
    cycles=cycleedges=scalar_cap=0
    for q in range(2,41):
        for a,b in ((2,1),(2,2),(2,3),(3,1),(3,2),(5,4)):
            scalar=scalar_energy_sandwich(q,a,b);cycle=packed_rank_cycle(q,a,b)
            assert cycle['status']=='EXACT_REAL_PACKED_RANK_CYCLE'
            assert scalar['cycle_density_lower']==F(2*cycle['fee'],q)
            assert cycle['height']<=(a+b)*q
            for before,residue,after,w in cycle['cycle']:
                assert literal_moment(after)==w
                assert sum(after)-sum(before)-1 in (0,-q)
                cycleedges+=1
            cap=uniform_cap_defect(q,a*q-1,a+b)
            pair=pair_energy_price(q,a*q-1)['energy_density']
            assert pair-2*cap['defect']<=scalar['energy_density_upper']
            assert scalar['cycle_density_lower']<=scalar['energy_density_upper']
            scalar_cap+=1;cycles+=1
    audit.update(exactActualPackedCycles=cycles,independentSetMomentCycleEdges=cycleedges,
                 exactScalarVsCapacityUpperChecks=scalar_cap)
    varied=hugeheights=0
    for _ in range(150):
        q=rng.randrange(2,71);a=rng.randrange(2,31);b=rng.randrange(1,61)
        scalar=scalar_energy_sandwich(q,a,b);cycle=packed_rank_cycle(q,a,b)
        assert cycle['energy_density']==scalar['cycle_density_lower']
        assert cycle['energy_density']<=scalar['energy_density_upper'];varied+=1
    for q in (2,3,5,8,12):
        a=(1<<100)+3;b=(1<<90)+7
        scalar=scalar_energy_sandwich(q,a,b);cycle=packed_rank_cycle(q,a,b)
        assert cycle['energy_density']==scalar['cycle_density_lower']
        assert cycle['energy_density']<=scalar['energy_density_upper'];hugeheights+=1
    audit.update(variedAllParameterCompactCycles=varied,hugeHeightCompactCyclesWithoutExpansion=hugeheights)

    models=states=prices=unknownprices=0;rows=[]
    cases=[(q,a,b) for q in range(2,6) for a,b in ((2,1),(2,2),(2,3),(3,1),(3,2))]
    cases.append((6,2,2))
    for q,a,b in cases:
        r=a*q-1;C=a+b;gens=(q,r,b*q+1)
        graph=graph_at_modulus(gens,objective='energy',modulus=q,max_states=6000,max_work=50000000)
        assert graph['status']=='exact'
        # Independently enumerate all capacity-bounded compositions, then
        # compare the entire normalized held image, not only the witness.
        expected={queue_state(z,q,r) for z in bounded_compositions(r,q,C)}
        assert expected==set(graph['states']);states+=len(expected);models+=1
        scalar=scalar_energy_sandwich(q,a,b)
        cert=intrinsic_cycle_certificate(graph,max_cycle_work=40000000,max_cells=5000000)
        if cert['status']=='exact':
            K=2*F(cert['mean'])
            assert scalar['cycle_density_lower']<=K<=scalar['energy_density_upper'];prices+=1
            rows.append(dict(q=q,a=a,b=b,states=len(expected),cycleLower=str(scalar['cycle_density_lower']),
                             truePrice=str(K),analyticUpper=str(scalar['energy_density_upper']),
                             maximumCycleLength=cert['cycleLength']))
        else:
            assert cert['status']=='UNKNOWN';unknownprices+=1
    audit.update(exactCompleteBoundedQueueModels=models,independentFullCapacityStates=states,
                 independentExactEnergyPriceSandwiches=prices,honestLargeCyclePriceLimits=unknownprices,
                 finitePriceRows=rows)

    finite=tail=nonempty=0;source_rows=[]
    for q in range(2,18):
        for a,b in ((2,1),(2,2),(3,2),(5,4)):
            cycle=packed_rank_cycle(q,a,b);T=cycle['height'];bridge=q*T
            sizes=sorted(set((1,max(1,bridge-1),max(1,bridge),bridge+q-1,bridge+17*q+3)))
            for n in sizes:
                source=finite_packed_source(n,q,a,b)
                assert source['status']=='EXACT_ORDINARY_PACKED_SOURCE'
                x=source['input'];Q=sum((i-v)**2 for i,v in enumerate(x))
                assert tuple(sorted(x))==tuple(range(n))
                assert source['Q']==Q and source['lower']<=Q<=source['upper']
                assert all(x[i]<x[i+g] for g in cycle['generators'] for i in range(n-g))
                bound=max(0,n-q*(T+1))*cycle['energy_density']
                assert Q>=bound
                if source['repeated_cycles']>0:nonempty+=1
                if n%q:tail+=1
                if q==8 and a==b==2 and n==bridge+17*q+3:
                    source_rows.append(dict(q=q,n=n,bridge=bridge,cycles=source['repeated_cycles'],
                                            Q=Q,lower=str(source['lower']),upper=str(source['upper'])))
                finite+=1
    audit.update(actualFiniteOrdinarySources=finite,nonemptyRepeatedCycleSources=nonempty,
                 nonmultipleLengthSourceCases=tail,actualFiniteSourceRows=source_rows)

    ordinary=paid=prefix_noops=0
    for q,a,b in ((2,2,1),(3,2,2),(4,2,2),(4,3,1),(5,2,1),(5,3,2)):
        scalar=scalar_energy_sandwich(q,a,b);gens=scalar['generators']
        for n in range(1,9):
            for x in permutations(range(n)):
                if not all(x[i]<x[i+g] for g in gens for i in range(n-g)):continue
                Q=sum((i-v)**2 for i,v in enumerate(x))
                assert Q<=n*scalar['energy_density_upper'];ordinary+=1
        for n in (9,17,32,65):
            raw=tuple(rng.sample(range(n),n));P=tuple(g for g in sorted(set(gens),reverse=True) if g<n)
            y,PW,PC,PB=ordinary_word(raw,P)
            assert all(y[i]<y[i+g] for g in gens for i in range(n-g))
            Q=sum((i-v)**2 for i,v in enumerate(y));assert Q<=n*scalar['energy_density_upper']
            suffix=(3,2,1);out,W,C,B=ordinary_word(y,suffix)
            assert ordinary_word(raw,P+suffix)==(out,PW+W,PC+C,PB+B)
            paid+=1
        n=500;source=finite_packed_source(n,q,a,b)
        P=tuple(g for g in sorted(set(gens),reverse=True) if g<n)
        out,W,C,B=ordinary_word(source['input'],P)
        assert out==source['input'] and W==0 and C==B==sum(n-g for g in P)
        prefix_noops+=1
    audit.update(exhaustiveOrdinaryEnergyUpperInputs=ordinary,
                 actualPaidArbitraryPrefixSuffixHistories=paid,
                 actualHeldSourceAcquisitionScansPaid=prefix_noops)

    sym=asym=huge=0
    for q in range(4,1002,2):
        density=symmetric_closed_cycle_density(q)
        assert density==F(2*q**4-2*q**3+5*q*q-10*q+8,24);sym+=1
    for a,b in ((2,1),(2,2),(3,1),(3,2),(5,4)):
        for q in (100,1000,10000,100000):
            s=scalar_energy_sandwich(q,a,b);lead=s['leading_coefficient']*q**4
            assert abs(s['cycle_density_lower']-lead)<=100*(a+b)**4*q**3
            assert abs(s['energy_density_upper']-lead)<=100*(a+b)**4*q**3
            asym+=1
    for exponent in (20,100,1000,10000):
        s=scalar_energy_sandwich(1<<exponent,3,2)
        assert s['cycle_density_lower']<=s['energy_density_upper'];huge+=1
    audit.update(exactSymmetricClosedCycleFormulas=sym,exactGrowingParameterLeadingChecks=asym,
                 hugeScalarSandwichesWithoutGraph=huge)
    unknown=0
    for result in (packed_rank_cycle(100,2,2,max_work=1),finite_packed_source(100,4,2,2,max_size=1),
                   finite_packed_source(100,40,2,2,max_work=1)):
        assert result['status']=='UNKNOWN';unknown+=1
    invalid=0
    for args in ((1,2,2),(3,1,2),(3,2,0)):
        try:scalar_energy_sandwich(*args)
        except ValueError:invalid+=1
        else:raise AssertionError('invalid parameters accepted')
    audit.update(actualUnknownBudgetBranches=unknown,actualInvalidParameterRejections=invalid)
    Path('scratch-root-bounded-queue-three-generator-energy-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
