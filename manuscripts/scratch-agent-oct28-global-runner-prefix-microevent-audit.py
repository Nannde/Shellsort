"""Literal microevents vs entry runner-prefix quantiles and old interlacing."""
from itertools import permutations
from random import Random
import json


def certificate(x,g,counts,full_cdf=True):
    N=len(x)
    held=[d for d in range(1,N) if all(x[k]<x[k+d] for k in range(N-d))]
    out=list(x)
    passW=passH=nonempty=0
    for i in range(g,N):
        lists=[sorted(x[r:i:g]) for r in range(g)]
        for r in range(g):
            for index,k in enumerate(range(r,i,g)):
                assert out[k]==lists[r][index]
                counts['prefix_order_statistic_values']+=1
        for d in held:
            for r in range(g):
                b=(r+d)%g;ell=(r+d-b)//g
                source=lists[r];target=lists[b]
                for k in range(ell,len(target)):
                    assert k-ell<len(source)
                    assert source[k-ell]<target[k]
                    counts['true_old_prefix_interlacings']+=1
                for value in (range(N+1) if full_cdf else []):
                    assert sum(z<value for z in target)<=sum(z<value for z in source)+min(len(target),ell)
                    counts['true_old_prefix_CDF_checks']+=1
        a=i%g;B=x[i]
        assert out[i]==B
        p=i
        rootsuccess=0
        while p>=g and out[p-g]>B:
            q=p-g;A=out[q];K=(p-a)//g
            assert A==lists[a][K-1]
            actual=sum(B<out[k]<A for k in range(q+1,p))
            predicted=0
            for k in range(q+1,p):
                r=k%g
                assert r!=a
                value=lists[r][k//g]
                assert out[k]==value
                predicted+=B<value<A
                counts['literal_rectangle_quantiles']+=1
            assert actual==predicted
            counts['actual_successful_microevents']+=1
            passW+=1;passH+=actual;rootsuccess+=1
            nextsuccess=K>=2 and lists[a][K-2]>B
            paired=[distance for distance in range(1,g)
                    if g-distance in held and g+distance in held]
            if nextsuccess:
                assert actual>=len(paired)
                counts['nonlast_actual_donor_gates']+=1
                counts['forced_actual_rectangle_donors']+=len(paired)
            for distance in range(1,g):
                if g-distance in held:
                    k=q+distance;r=k%g;w=(a+distance)//g
                    Z=lists[r][K-1+w]
                    plus=sorted(lists[a]+[B])
                    assert Z<plus[K]==A
                    counts['one_sided_low_included_upper_checks']+=1
                if g-distance not in held or g+distance not in held:
                    continue
                k=q+distance;r=k%g;w=(a+distance)//g
                Z=lists[r][K-1+w]
                if K>=2:
                    assert lists[a][K-2]<Z
                    counts['two_cross_lower_neighbor_checks']+=1
                if K<len(lists[a]):
                    assert Z<lists[a][K]
                    counts['two_cross_upper_neighbor_checks']+=1
            residues=[distance for distance in range(1,g)
                      if g-distance in held and g+distance in held]
            if K>=2 and K<len(lists[a]) and lists[a][K-2]>B:
                assert lists[a][K]-A>=len(residues)-actual+1
                counts['two_cross_interior_gap_gates']+=1
                if len(residues)>actual:
                    counts['positive_two_cross_extra_rank_points']+=len(residues)-actual
            for L in range(2,7):
                complement_residues={}
                for d in held:
                    if 0<d<L*g and L*g-d in held and d%g:
                        quotient,rem=divmod(d,g)
                        z=lists[(a+rem)%g][K-1+(a+rem)//g]
                        lo=K-quotient-1;hi=K+L-quotient-1
                        if lo>=0:
                            assert lists[a][lo]<z
                            counts['complement_lower_neighbor_checks']+=1
                        if hi<len(lists[a]):
                            assert z<lists[a][hi]
                            counts['complement_upper_neighbor_checks']+=1
                        plus=sorted(lists[a]+[B])
                        if hi<len(plus):
                            assert z<plus[hi]
                            counts['complement_low_included_upper_checks']+=1
                        complement_residues[rem]=quotient
                if K>=L and K+L-1<len(lists[a]) and lists[a][K-L]>B:
                    assert lists[a][K+L-1]-A>=len(complement_residues)-actual+L
                    counts['complement_interior_band_gates']+=1
                    if len(complement_residues)>actual:
                        counts['positive_complement_extra_rank_points']+=len(complement_residues)-actual
                if K>=L and K+L-2<len(lists[a]) and lists[a][K-L]>B:
                    assert lists[a][K+L-2]-A>=len(complement_residues)-actual+L-1
                    counts['low_included_complement_band_gates']+=1
            out[p]=A;out[q]=B;p=q
        nonempty+=rootsuccess>0
    assert all(out[k]<out[k+g] for k in range(N-g))
    drop=sum(x[a]>x[b] for a in range(N) for b in range(a+1,N))-sum(out[a]>out[b] for a in range(N) for b in range(a+1,N))
    assert drop==passW+2*passH
    D=sum(g-r in held and g+r in held for r in range(1,g))
    assert (2*D+1)*passW<=drop+2*D*nonempty
    counts['actual_aggregate_move_drop_gates']+=1
    counts['complete_real_passes']+=1


def literal_history():
    N=1024;m=N//2
    x=[z for r in range(m) for z in (m+r,r)]
    fees=[];saved=None
    for g in [2,4,3,1]:
        before=list(x);W=C=S=I=H=last=0
        for i in range(g,N):
            S+=1;B=x[i];p=i;success=0
            while p>=g:
                C+=1
                if x[p-g]<B:
                    break
                A=x[p-g]
                h=sum(B<x[k]<A for k in range(p-g+1,p))
                if g==3:
                    nextsuccess=p>=2*g and x[p-2*g]>B
                    if nextsuccess:
                        assert h>=1
                    else:
                        last+=1
                H+=h
                x[p]=A;x[p-g]=B;p-=g;W+=1;success+=1
            I+=success>0
        if g in [2,4]:
            assert W==0
        if g==3:
            delta=W+2*H
            assert 3*W<=delta+2*I and last==I
            saved=dict(gap=g,D_g=1,moves=W,nonempty_insertions=I,
                       literal_occupancy_sum=H,ordinary_inversion_drop=delta,
                       last_successes=last,aggregate_slack=delta+2*I-3*W)
        fees.append(dict(gap=g,moves=W,comparisons=C,scans=S))
    assert x==list(range(N))
    return dict(N=N,word=[2,4,3,1],passes=fees,actual_two_cross_certificate=saved)


if __name__=='__main__':
    names=['prefix_order_statistic_values','true_old_prefix_interlacings',
           'true_old_prefix_CDF_checks','literal_rectangle_quantiles',
           'actual_successful_microevents','two_cross_lower_neighbor_checks',
           'two_cross_upper_neighbor_checks','complete_real_passes']
    names+=['two_cross_interior_gap_gates','complement_lower_neighbor_checks',
            'complement_upper_neighbor_checks','complement_interior_band_gates',
            'positive_two_cross_extra_rank_points','positive_complement_extra_rank_points']
    names+=['nonlast_actual_donor_gates','forced_actual_rectangle_donors',
            'one_sided_low_included_upper_checks','complement_low_included_upper_checks',
            'actual_aggregate_move_drop_gates']
    names+=['low_included_complement_band_gates']
    counts={name:0 for name in names}
    for N in range(2,7):
        for x in permutations(range(N)):
            for g in range(1,N):
                certificate(x,g,counts)
    rng=Random(281028)
    for N in [16,31,64]:
        for trial in range(20):
            x=list(range(N));rng.shuffle(x)
            # Real acquired old constraints, not a hypothetical entry class.
            for old in [N//2+1,max(1,N//3)]:
                for r in range(old):
                    values=sorted(x[r::old]);x[r::old]=values
            certificate(x,rng.randrange(1,N),counts)
    for m,g in [(8,3),(16,3),(32,9),(48,17)]:
        x=tuple(z for r in range(m) for z in (m+r,r))
        certificate(x,g,counts)
    for trial in range(40):
        N=32
        x=list(range(N));rng.shuffle(x)
        for r in range(2):
            x[r::2]=sorted(x[r::2])
        certificate(x,3 if trial%2 else 5,counts,False)
    literal=literal_history()
    with open('scratch-agent-oct28-global-runner-prefix-microevent-audit.json','w') as f:
        json.dump(dict(counts=counts,literal_original=literal,failures=0),f,indent=2)
    print(json.dumps(dict(counts=counts,literal_original=literal,failures=0),indent=2))
