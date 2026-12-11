from itertools import product,permutations,combinations
from collections import Counter
from fractions import Fraction
from math import comb,prod,factorial
from pathlib import Path
from random import Random
import json
from scratch_root_stochastic_cycle_edge_transport import (
    capacities,probability,good,starts,ratio,state_from_counts_order,
    marker_fee,cycle_fee,flow_measure,finite_mean_lower)
from scratch_root_periodic_first_active_branching import cost


def inputs(N,k):
    ell=capacities(N,k);a=[0]*k;x=[0]*N
    def rec(rank):
        if rank==N:yield tuple(x);return
        for r in range(k):
            if a[r]<ell[r]:
                x[r+k*a[r]]=rank;a[r]+=1
                yield from rec(rank+1)
                a[r]-=1
    yield from rec(0)


def literal(x,word):
    a=list(x);N=len(a);W=C=0;fees=[0]*N;cf=[0]*N;ef=[0]*N
    for g in word:
        pos={v:i for i,v in enumerate(a)}
        for i in range(g,N):
            key=a[i];j=i
            while j>=g:
                C+=1;cf[key]+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1;fees[key]+=1
            a[j]=key
        for site,v in enumerate(a):ef[v]+=abs(site-pos[v])//g
    return tuple(a),W,C,fees,cf,ef


def window_input(N,k,a,order):
    assigned={};tau=sum(a)
    low=sorted(r+k*j for r in range(k) for j in range(a[r]))
    for rank,site in enumerate(low):assigned[site]=rank
    for index,r in enumerate(order):assigned[r+k*a[r]]=tau+index
    high=sorted(i for i in range(N) if i not in assigned)
    for rank,site in enumerate(high,tau+k):assigned[site]=rank
    return tuple(assigned[i] for i in range(N))


def main():
    rng=Random(493);A=Counter()
    cases=[(4,2),(5,2),(6,2),(6,3),(7,2),(7,3),(8,2),(8,3),(8,4),(9,3)]
    for N,k in cases:
        ell=capacities(N,k)
        word=tuple(rng.randrange(1,N) for _ in range(4))+(1,)
        total=0;Wmean=Fraction(0);flow_cost=Fraction(0)
        actual_total=0
        for x in inputs(N,k):
            y,W,C,fees,cf,ef=literal(x,word)
            assert y==tuple(range(N));actual_total+=W;total+=1
            # All fee/marker interpretations tested on whole ordinary inputs.
            byrank=[x.index(rank)%k for rank in range(N)];a=[0]*k
            for rank,r in enumerate(byrank):
                w,c,e=marker_fee(N,k,tuple(a),r,word)
                assert (w,c,e)==(fees[rank],cf[rank],ef[rank])
                a[r]+=1;A['ordinary_rank_edge_W_C_E_identities']+=1
            A['uniform_INPUT_literal_histories']+=1
        for a in product(*(range(n+1) for n in ell)):
            t=sum(a);P=probability(N,k,a)
            if t==N:continue
            for r in range(k):
                if a[r]==ell[r]:continue
                f=marker_fee(N,k,a,r,word)[0]
                flow=P*Fraction(ell[r]-a[r],N-t)
                Wmean+=flow*f;A['exact_true_rank_edge_flows']+=1
        assert Wmean==Fraction(actual_total,total)
        syn=flow_measure(N,k)
        assert syn['status']=='EXACT'
        for (b,r),f in syn['flow'].items():
            t=sum(b);actual=probability(N,k,b)*Fraction(ell[r]-b[r],N-t)
            assert f<=24*k*actual
            flow_cost+=f*marker_fee(N,k,b,r,word)[0]
            A['auxiliary_aggregate_edge_flows']+=1
        # Independent all-permutation cycle integration.
        cycle_sum=Fraction(0)
        seen_states={}
        for a in product(*(range(n+1) for n in ell)):
            if sum(a) in starts(N) and all(v<n for v,n in zip(a,ell)):
                tau=sum(a)
                for order in permutations(range(k)):
                    key=(tau,state_from_counts_order(a,order))
                    assert key not in seen_states
                    seen_states[key]=(a,order)
                    A['fixed_tau_counts_order_state_injections']+=1
            if sum(a) not in starts(N) or not good(N,k,a) or any(v==n for v,n in zip(a,ell)):continue
            for order in permutations(range(k)):
                u=state_from_counts_order(a,order)
                periodic,steps=cost(u,word)
                F=cycle_fee(N,k,a,order,word)
                assert F[0]==periodic
                periodicE=sum(sum(abs(v-w) for v,w in zip(before,after))//g
                              for before,after,fee,g,index in steps)
                assert F[2]==periodicE
                x=window_input(N,k,a,order)
                y,W,C,fees,cf,ef=literal(x,word)
                tau=sum(a)
                assert F==(sum(fees[tau:tau+k]),sum(cf[tau:tau+k]),sum(ef[tau:tau+k]))
                cycle_sum+=probability(N,k,a)*periodic/factorial(k)
                A['all_order_actual_periodic_cycle_calibrations']+=1
        assert cycle_sum==flow_cost<=24*k*Wmean
        if flow_cost:A['nonzero_auxiliary_cycle_integrals']+=1
        A['exact_all_input_cycle_edge_integrals']+=1
    # Larger arbitrary order calibrations with genuinely non-canonical orders.
    for N in range(15,101,5):
        for k in range(2,7):
            ell=capacities(N,k);a=tuple(rng.randrange(n) for n in ell)
            order=list(range(k));rng.shuffle(order)
            word=tuple(rng.randrange(1,N) for _ in range(6))+(1,)
            u=state_from_counts_order(a,order);periodic,steps=cost(u,word)
            F=cycle_fee(N,k,a,order,word)
            x=window_input(N,k,a,order)
            y,W,C,fees,cf,ef=literal(x,word);tau=sum(a)
            assert F==(sum(fees[tau:tau+k]),sum(cf[tau:tau+k]),sum(ef[tau:tau+k]))
            assert F[0]==periodic
            assert F[2]==sum(sum(abs(v-w) for v,w in zip(before,after))//g
                             for before,after,fee,g,index in steps)
            A['larger_noncanonical_periodic_numeric_bridges']+=1
    # Exact Harnack ratios under the theorem's large-N hypotheses.
    for k in [2,3,4,5,8,12,24,32]:
        for multiplier in [1,3,19]:
            N=1024*k**4*multiplier+17;ell=capacities(N,k)
            for _ in range(30):
                t=rng.randrange((N+2)//3+k,N//2+1)
                b=[t*n//N for n in ell]
                for i in range(t-sum(b)):b[i%k]+=1
                assert good(N,k,b,strong=True)
                r=rng.randrange(k);others=[i for i in range(k) if i!=r]
                subsets=list(combinations(others,rng.randrange(k))) if k<=5 else [tuple(i for i in others if rng.randrange(2))]
                for S in subsets:
                    a=list(b)
                    for i in S:a[i]-=1
                    assert sum(a) in starts(N) and good(N,k,a)
                    h=ratio(N,k,a,S)
                    assert Fraction(1,2)<=h<=3
                    assert Fraction(ell[r]-b[r],N-t)<=Fraction(4,k)
                    assert Fraction(ell[r]-b[r],N-t)>=Fraction(1,8*k)
                    A['large_exact_Harnack_and_true_color_ratios']+=1
            assert Fraction(128*k**4,N)<=Fraction(1,8)
            A['typical_mass_Chebyshev_bounds']+=1
    # Complete auxiliary edge coefficients on an interior strongly-good b,
    # using normalized probabilities so huge count grids need not be built.
    for k in range(2,8):
        N=1024*k**4+11;ell=capacities(N,k);t=5*N//12
        b=[t*n//N for n in ell]
        for i in range(t-sum(b)):b[i]+=1
        assert good(N,k,b,strong=True)
        for r in range(k):
            norm=Fraction(0);others=[i for i in range(k) if i!=r]
            for j in range(k):
                for S in combinations(others,j):
                    a=list(b)
                    for i in S:a[i]-=1
                    assert good(N,k,a) and sum(a) in starts(N)
                    norm+=ratio(N,k,a,S)/Fraction(k*comb(k-1,j))
            assert Fraction(1,2)<=norm<=3
            actual=Fraction(ell[r]-b[r],N-t)
            assert actual<=Fraction(8,k)*norm
            assert norm<=24*k*actual
            A['complete_two_sided_normalized_cycle_edge_flows']+=1
    # Bit-integer finite certificates; no floating asymptotic extrapolation.
    for exponent in [32,64,128,256,512]:
        N=2**exponent
        for k in [2,3,4,8,16]:
            plain=finite_mean_lower(N,k)
            assert plain['status']=='LOWER_BOUND' and plain['value']>0
            C=plain['C'];h=plain['h'];R=plain['R']
            assert (4*C*R**h)**2<=factorial(k)**2*N**(k-1)
            refined=finite_mean_lower(N,k,passes=exponent)
            assert refined['value']>=plain['value']
            if refined['mode']=='signed net-code':
                q=refined['q'];h=refined['h']
                assert (4*C*(q+1)**(k*exponent)*q**(2*h))**2<=factorial(k)**2*N**(k-1)*(q-1)**(2*k*exponent)
                A['strict_pass_count_refinements']+=1
            A['large_integer_uniform_mean_certificates']+=1
    assert finite_mean_lower(100,3)['value']==0
    assert finite_mean_lower(10**30,300)['status']=='UNKNOWN'
    assert flow_measure(100,10,max_states=10)['status']=='UNKNOWN'
    A['resource_UNKNOWN_and_smallN_zero_boundaries']+=3
    result=dict(status='passed',counts=dict(A),lean_verified=False)
    Path('scratch-root-stochastic-cycle-edge-transport-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':main()
