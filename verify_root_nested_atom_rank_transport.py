"""Independent finite verification of new532 positive atom transport."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from math import gcd, lcm
from random import Random
import json
from scratch_root_nested_atom_rank_transport import (
    atom_state,nested_reserves,universal_atom_caps,sharp_weighted_reserve_cap,
    positive_rank_histograms,positive_reserve_decomposition,micro_rank_transport,
    running_gcd_ledger,uniform_word_bound,
)
from scratch_root_crt_paid_acquisition import crt_acquisition_witness
from scratch_root_crt_tensor_rank_budget import prefix_atom_profiles


def independent_state(x,d):
    I=Q=0; ranks=[0]*len(x)
    for r in range(min(d,len(x))):
        sites=list(range(r,len(x),d));keys=[x[i] for i in sites]
        rr={v:sum(w<v for w in keys) for v in keys}
        for j,i in enumerate(sites):
            ranks[i]=rr[x[i]];Q+=(j-ranks[i])**2
        I+=sum(keys[i]>keys[j] for i in range(len(keys)) for j in range(i+1,len(keys)))
    assert Q%2==0
    return dict(inversions=I,energy=d*Q//2,half=Q//2,ranks=tuple(ranks))


def ordinary(x,word):
    # Independent standard insertion: saved key plus right shifts.
    # Production ledger uses conceptual endpoint swaps instead.
    x=list(x);W=C=B=0
    for g in word:
        for outer in range(g,len(x)):
            B+=1;j=outer;key=x[outer]
            while j>=g:
                C+=1
                if x[j-g]<key:break
                x[j]=x[j-g];W+=1;j-=g
            x[j]=key
    return tuple(x),W,C,B,()


def mobius(n):
    value=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;value=-value
            if n%p==0:return 0
            while n%p==0:n//=p
        p+=1
    if n>1:value=-value
    return value


def main():
    rng=Random(532);out=dict(status='passed')
    inputs=states=reserve_checks=weighted=0
    for n in range(1,8):
        rev=tuple(range(n-1,-1,-1))
        caps={d:universal_atom_caps(n,d) for d in range(1,n+2)}
        for d in caps:
            got=independent_state(rev,d)
            assert got['energy']==caps[d]['energy'] and got['inversions']==caps[d]['inversions']
        edges=[(e,d,F(e+d,d+1)) for d in range(1,n+2) for e in range(1,d+1) if d%e==0]
        sharp=sharp_weighted_reserve_cap(n,edges)
        reverseE=reverseI=F(0)
        for e,d,w in edges:
            reverseE+=w*(independent_state(rev,e)['energy']-independent_state(rev,d)['energy'])
            reverseI+=w*(independent_state(rev,e)['inversions']-independent_state(rev,d)['inversions'])
        assert sharp['energy_cap']==reverseE and sharp['inversion_cap']==reverseI
        for x in permutations(range(n)):
            data={d:independent_state(x,d) for d in caps}
            for d,s in data.items():
                got=atom_state(x,d)
                assert got['energy']==s['energy'] and got['inversions']==s['inversions']
                assert got['ranks']==s['ranks'] and got['half_local_Q']==s['half']
                states+=1
            totalE=totalI=F(0)
            for e,d,w in edges:
                RE=data[e]['energy']-data[d]['energy'];RI=data[e]['inversions']-data[d]['inversions']
                assert 0<=RE<=caps[e]['energy']-caps[d]['energy']
                assert 0<=RI<=caps[e]['inversions']-caps[d]['inversions']
                totalE+=w*RE;totalI+=w*RI;reserve_checks+=1
            assert totalE<=sharp['energy_cap'] and totalI<=sharp['inversion_cap']
            weighted+=1;inputs+=1
    out.update(exhaustiveOrdinaryInputs=inputs,independentLocalRankStates=states,
               allNestedReserveChecks=reserve_checks,commonWeightedExtremumChecks=weighted)

    histograms=mobius_checks=supermodular=0
    for n in range(1,7):
        for x in permutations(range(n)):
            got=positive_rank_histograms(x)
            assert got['status']=='EXACT_POSITIVE_DIVISOR_ZETA'
            L={d:independent_state(x,d)['half'] for d in range(1,n+2)}
            for d in range(1,n):
                value=sum(mobius(m)*L[m*d] for m in range(1,(n-1)//d+1))
                assert value==got['histogram'][d]>=0
                mobius_checks+=1
            for d in range(1,n+2):
                for e in range(1,n+2):
                    joint=L.get(lcm(d,e),0)
                    assert L[gcd(d,e)]+joint>=L[d]+L[e]
                    supermodular+=1
            histograms+=1
    out.update(positivePairTripleHistograms=histograms,exactMobiusAtomChecks=mobius_checks,
               exactDivisorSupermodularChecks=supermodular)

    decompositions=0
    for n in range(1,6):
        for x in permutations(range(n)):
            for d in range(1,n+2):
                for e in range(1,d+1):
                    if d%e:continue
                    result=positive_reserve_decomposition(x,e,d)
                    assert result['reserve']==result['remaining_coarse_energy']+result['foreign_rank_term']
                    decompositions+=1
    micros=0
    for n in range(2,6):
        for x in permutations(range(n)):
            for i in range(n):
                for j in range(i+1,n):
                    if x[i]<x[j]:continue
                    for d in range(1,n+2):
                        result=micro_rank_transport(x,i,j,d)
                        e=gcd(d,j-i)
                        before=nested_reserves(x,e,d)
                        after=nested_reserves(result['after'],e,d)
                        ell=before['coarse']['ranks'][i]-before['coarse']['ranks'][j]
                        assert result['delta']+(j-i)*ell==before['energy_reserve']-after['energy_reserve']
                        micros+=1
    out.update(exactPositiveProjectionDecompositions=decompositions,
               exactExternalAndInternalMicroswaps=micros)

    histories=stage_count=future_layers=0
    for n in range(1,9):
        for _ in range(35):
            x=list(range(n));rng.shuffle(x)
            if n==1:word=()
            else:word=tuple(rng.randrange(1,n) for _ in range(rng.randrange(0,6)))
            d0=rng.randrange(1,n+3)
            got=running_gcd_ledger(x,word,initial_divisor=d0,max_work=10**10)
            assert got['status']=='EXACT_RUNNING_GCD_SHARED_LEDGER'
            y,W,C,B,trace=ordinary(x,word)
            assert (got['output'],got['moves'],got['comparisons'],got['scans'])==(y,W,C,B)
            assert got['actual_total']==W+C+B
            assert got['energy_purchase']==got['initial_energy_fund']-got['preactivation_refund']
            matrix=got['foreign_rank_occupation']
            triangular_refund=sum((F(word[s],word[j])*matrix[s][j]
                                   for j in range(len(word)) for s in range(j)),F(0))
            assert triangular_refund==got['preactivation_refund']
            assert got['coarsest_rank_excess']==got['local_excess_refund']+sum(sum(row) for row in matrix)
            uniform=uniform_word_bound(n,word,initial_divisor=d0)
            assert W<=uniform['moves_upper'] and C<=uniform['comparisons_upper']
            assert W+C+B<=uniform['total_upper']
            for i,st in enumerate(got['ledger']):
                cap=universal_atom_caps(n,st['new_divisor'])['energy']-universal_atom_caps(n,st['old_divisor'])['energy']
                assert 0<=st['purchase_energy']<=got['initial_energy_reserves'][i]<=cap
                assert st['purchase_energy']==got['initial_energy_reserves'][i]-got['preactivation_energy_losses'][i]
                assert st['purchase_inversions']==got['initial_inversion_reserves'][i]-got['preactivation_inversion_losses'][i]
                stage_count+=1
                future_layers+=len(got['ledger'])-i-1
            histories+=1
    out.update(actualArbitraryWordLedgers=histories,actualActivationStages=stage_count,
               futureLayerBeforeActivationChecks=future_layers,
               exactTriangularForeignOccupationLedgers=histories)

    crt_histories=class_caps=0
    for ms in [(2,3),(3,2),(3,4),(2,3,5)]:
        for n in (11,19,31):
            witness=crt_acquisition_witness(n,ms)
            q=witness['bound']['q'];word=tuple(g for g in witness['bound']['generators'][1:] if g<n)
            start=ordinary(witness['input'],(q,))[0]
            got=running_gcd_ledger(start,word,initial_divisor=q,max_size=40,max_work=10**14)
            assert got['initial_atom']['energy']==got['initial_atom']['inversions']==0
            profiles=prefix_atom_profiles(ms)
            cur=start;actual_index=0
            for profile,g in zip(profiles,witness['bound']['generators'][1:]):
                if g>=n:continue
                cur=ordinary(cur,(g,))[0]
                d=profile['divisor'];scalar=profile['quotient']
                state=independent_state(cur,d)
                assert state['energy']<=F(d*n,2)*scalar['energy_density_upper']
                assert state['inversions']<=n*scalar['move_density_upper']
                assert got['ledger'][actual_index]['new_divisor']==d
                actual_index+=1;class_caps+=1
            crt_histories+=1
    out.update(actualPaidCRTPrefixInterfaces=crt_histories,actualCRTPrefixClassBounds=class_caps)

    # A first real gap1 insertion can grow local energy by an arbitrary lever arm.
    sharp_families=0
    for t in (1,2,3,5,10,30,100):
        n=2*t+2;x=(2,0)+tuple(range(3,n))+(1,)
        result=micro_rank_transport(x,0,1,2)
        assert result['delta']==2*t
        assert atom_state(x,1)['energy']-atom_state(result['after'],1)['energy']==2
        assert nested_reserves(x,1,2)['energy_reserve']-nested_reserves(result['after'],1,2)['energy_reserve']==2*t+2
        sharp_families+=1
    x=(2,0,4,3,5,1);y=ordinary(x,(2,))[0]
    assert nested_reserves(x,1,5)['energy_reserve']==8
    assert nested_reserves(y,1,5)['energy_reserve']==9
    out.update(exactUnboundedRegenerationPaymentFamilies=sharp_families,
               outsideInternalMonotonicityCalibration=1)

    huge=0
    for exponent in (100,1000,10000):
        n=2**exponent+1
        bound=uniform_word_bound(n,(n//2,12,6,5,1,1))
        assert bound['moves_upper']<=universal_atom_caps(n,1)['inversions']
        assert bound['scans']==sum(n-g for g in (n//2,12,6,5,1,1))
        huge+=1
    out['hugeAllWordScalarBounds']=huge
    unknowns=[positive_rank_histograms(tuple(range(10)),max_work=1),
              running_gcd_ledger(tuple(range(10)),(3,1),max_size=3),
              running_gcd_ledger(tuple(range(10)),(3,1),max_work=1)]
    assert all(u['status']=='UNKNOWN' and u.get('ledger') is None and u.get('histogram') is None for u in unknowns)
    out['unknownWithoutPartialLedger']=len(unknowns)
    rejects=0
    for thunk in [lambda: nested_reserves((1,0),2,3),
                  lambda: atom_state((1,1),1),
                  lambda: uniform_word_bound(5,(5,)),
                  lambda: running_gcd_ledger((1,0),(0,)),
                  lambda: sharp_weighted_reserve_cap(5,[(1,2,F(-1))])]:
        try:thunk()
        except ValueError:rejects+=1
    assert rejects==5
    out['invalidClaimsRejected']=rejects
    Path('scratch-root-nested-atom-rank-transport-audit.json').write_text(
        json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(out,ensure_ascii=False))


if __name__=='__main__':main()
