"""Independent periodic cycle-sort reference and literal finite original bridge.

No registered outputs are overwritten. All lower values are explicitly lower
bounds, never a complete minimax optimum claimed from finite examples.
"""
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
from math import gcd
import json,random
from scratch_root_periodic_first_active_branching import (
    validate,to_array,to_inverse,period_pass,states,cost,first_active,
    constants,finite_lower,paired_family,finite_source)
from scratch_root_periodic_first_active_branching import witness


def independent_pass(v,g):
    k=len(v);common=gcd(k,g);length=k//common;period=length*g
    output=[None]*k;fee=0
    for root in range(common):
        colors=[(root+j*g)%k for j in range(length)]
        lifts=[v[r]+j*g for j,r in enumerate(colors)]
        fee+=sum(abs((lifts[j]-lifts[i])//period)
                 for i in range(length) for j in range(i+1,length))
        residues=sorted(a%period for a in lifts)
        assert len(set(residues))==length
        mass=sum(lifts)-sum(residues);assert mass%period==0
        offset,rotation=divmod(mass//period,length)
        values=residues[rotation:]+[a+period for a in residues[:rotation]]
        for j,r in enumerate(colors):output[r]=values[j]+offset*period-j*g
    return tuple(output),fee


def literal(x,word):
    a=list(x);W=C=0;rows=[]
    for g in word:
        beforeW=W
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
        rows.append((tuple(a),W-beforeW))
    return tuple(a),W,C,rows


def inverse_period_fee_by_larger(u,g):
    v=to_array(u);k=len(u);D=max(map(abs,u),default=0);ans=[0]*k
    # Enumerate actual right-pair inversions by physical period, reattribute
    # each to its larger named key residue.
    for i in range(k):
        A=i+v[i]
        for lag in range(1,2*D//g+1):
            j=i+lag*g;B=j+v[j%k]
            if A>B:ans[A%k]+=1
    return ans


def main():
    A=Counter();rng=random.Random(484)
    cases=[(2,D) for D in range(1,13)]
    cases +=[(3,D) for D in range(1,10)]
    cases +=[(4,D) for D in range(1,8)]
    cases +=[(5,D) for D in range(1,7)]+[(6,4)]
    for k,D in cases:
        universe=states(k,D,max_states=50000)
        assert universe["status"]=="EXACT"
        U=universe["states"];Uset=set(U);c=constants(k,D)
        for trial in range(12):
            word=tuple(rng.randrange(1,2*D+2) for _ in range(8))+(1,)
            groups=defaultdict(list);counts=Counter()
            fees={}
            for u in U:
                total,trace=cost(u,word);counts[total]+=1;fees[u]=total
                for current,parent,fee,g,index in trace:
                    output,w=independent_pass(to_array(current),g)
                    assert (to_inverse(output),w)==(parent,fee)
                    assert parent in Uset
                    beforeI=period_pass(current,1)[1]
                    afterI=period_pass(parent,1)[1]
                    assert beforeI-afterI>=fee
                    A["independent_periodic_pass_crosschecks"]+=1
                child=first_active(u,word)
                if child is None:assert not any(u) and total==0;continue
                assert total==child["fee"]+cost(child["parent"],word)[0]
                assert 0<child["z"]<=2*D-child["g"]
                key=(child["parent"],child["fee"],child["n"],
                     child["a"],child["b"],child["g"]%k)
                groups[key].append(child)
                A["first_active_state_parent_edges"]+=1
            for group in groups.values():
                group.sort(key=lambda r:r["index"])
                assert len({r["g"] for r in group})==len(group)
                assert len(group)<=c["B"]
                for prev,row in zip(group,group[1:]):
                    assert prev["g"]>=row["g"]+row["z"]>row["g"]
                    assert prev["z"]>=row["L"]*row["z"]>=2*row["z"]
                    A["geometric_same_parent_digit_branch_pairs"]+=1
                A["all_geometric_branch_groups"]+=1
            running=0
            for fee in range(max(counts)+1):
                running+=counts[fee]
                assert running<=c["R"]**fee
                if fee:
                    upper=c["L"]*sum(c["P"]**j*counts[fee-j] for j in range(1,fee+1))
                    assert counts[fee]<=upper
                A["all_height_state_capacity_coefficients"]+=1
            A["complete_bounded_periodic_universes"]+=1
    # Arbitrary orders/repeats/gcds and exact finite numerical-core histories.
    for k in range(2,10):
        for multiplier in (16,24,40,64):
            N=k*multiplier+1;bound=finite_lower(N,k)
            assert bound["status"]=="LOWER_BOUND"
            family=paired_family(k,bound["D"],max_states=50000)
            if family["status"]!="EXACT":continue
            for trial in range(6):
                word=tuple(rng.randrange(1,N) for _ in range(7))
                word+=(max(1,k-1),max(1,k+1),1)
                chosen=max(family["states"],key=lambda u:cost(u,word)[0])
                total,trace=cost(chosen,word)
                assert total>=bound["cost_lower"]
                raw,x=finite_source(chosen,N)
                y,W,C,finite_trace=literal(raw,word)
                yy,WW,CC,_=literal(x,word)
                assert W==WW and C==CC and yy==tuple(range(N))
                assert W>=bound["complete_periods"]*total>=bound["value"]
                D=bound["D"];central=list(range(D,N-D))
                protected=0;credit=[0]*k
                for (current,parent,fee,g,index),(finite,actualW) in zip(trace,finite_trace):
                    for a in central:
                        expected=a+parent[a%k]
                        assert finite[expected]==a
                        A["whole_word_protected_key_positions"]+=1
                    perkey=inverse_period_fee_by_larger(current,g)
                    assert sum(perkey)==fee
                    credit=[a+b for a,b in zip(credit,perkey)]
                    before=raw if index==0 else finite_trace[index-1][0]
                    protected_stage=sum(before[i]>before[j]
                         and D<=before[i]<N-D and D<=before[j]<N-D
                         for i in range(N) for j in range(i+g,N,g))
                    assert protected_stage<=actualW
                    protected+=protected_stage
                lower=sum(credit[a%k] for a in range(3*D,N-D))
                assert protected>=lower>=bound["complete_periods"]*total
                A["same_original_finite_lower_transfers"]+=1
                A["all_arity_word_bound_attainers"]+=1
    for N,k in ((100,10),(1000,3),(10000,5),(10**6,7),(10**12,11),(10**30,101)):
        b=finite_lower(N,k)
        if b["status"]=="LOWER_BOUND":
            K=b["cost_lower"]
            assert b["R"]**K>=b["family"]
            assert K==0 or b["R"]**(K-1)<b["family"]
            assert b["complete_periods"]*2*k>=N
            A["large_parameter_integer_bounds"]+=1
    assert finite_lower(20,3)["status"]=="UNKNOWN"
    assert paired_family(20,200,max_states=10)["status"]=="UNKNOWN"
    A["resource_or_size_unknowns"]=2
    for N,k in ((128,3),(256,5),(512,7),(1000,3)):
        word=tuple(rng.randrange(1,N) for _ in range(8))+(1,)
        certificate=witness(N,k,word,max_family_states=10000)
        assert certificate["status"]=="WITNESS"
        _,actual,_,_=literal(certificate["input"],word)
        assert actual>=certificate["certified_actual_moves_at_least"]
        A["bounded_witness_api_literal_attainers"]+=1
    assert witness(10000,20,(2,1),max_family_states=10)["status"]=="UNKNOWN"
    A["resource_or_size_unknowns"]+=1
    out=dict(scope="all-arity first-active ancestry, no scan/passcount lower and actual finite originals",
             leanVerified=False,**dict(A))
    Path("scratch-root-periodic-first-active-branching-audit.json").write_text(
        json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out),flush=True)


if __name__=="__main__":main()
