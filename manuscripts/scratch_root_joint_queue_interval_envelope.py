"""Joint retained-order intervals and polynomial cubic energy certificates.

No state graph enumeration, no file writes. Every supplied extra order is
part of the actual entry assumption. UNKNOWN never carries partial prices.
"""
from fractions import Fraction as F
from heapq import heappush,heappop
from scratch_root_coprime_pair_cubic_energy import pair_energy_price,extra_order_energy_credit
from scratch_root_energy_cycle_green import compatible_energy_ceiling


def joint_edge_intervals(q,r,extras=(),*,max_modulus=512,max_work=30000000):
    info=pair_energy_price(q,r);q,r=info['q'],info['r'];extras=tuple(extras)
    if q<2:raise ValueError('nontrivial ordered coprime pair required')
    if any(type(g) is not int or g<1 for g in extras):raise ValueError('positive extra orders required')
    unknown=lambda reason:dict(status='UNKNOWN',intervals=None,reason=reason)
    if q>max_modulus:return unknown('modulus budget')
    gens=tuple(sorted(set((q,r)+extras)));work=q**3+q*q+q*len(gens)
    if max_work is not None and work>max_work:return unknown('difference-closure work budget')
    w=[None]*q;w[0]=0;heap=[(0,0)]
    while heap:
        value,s=heappop(heap)
        if w[s]!=value:continue
        for g in gens:
            t=(s+g)%q;z=value+g
            if w[t] is None or z<w[t]:w[t]=z;heappush(heap,(z,t))
    # Both a and a+e_0 must be full S-ideals.  These integer difference
    # constraints exactly describe ALL legal rank edges with active residue0.
    D=[[(w[(t-s)%q]+s-t)//q-int(t==0 and s!=0) for t in range(q)] for s in range(q)]
    for k in range(q):
        for s in range(q):
            via=D[s][k]
            for t in range(q):
                candidate=via+D[k][t]
                if candidate<D[s][t]:D[s][t]=candidate
    assert all(D[s][s]==0 for s in range(q))
    lower=[];upper=[]
    for j in range(q):
        prev=(j-1)*r%q;cur=j*r%q
        offset=(r+prev-cur)//q-int(j==0)
        lower.append(offset-D[prev][cur]);upper.append(offset+D[cur][prev])
    assert all(0<=a<=b for a,b in zip(lower,upper))
    assert sum(lower)<=r-1<=sum(upper)
    return dict(status='EXACT_JOINT_EDGE_INTERVALS',q=q,r=r,generators=gens,
                apery=tuple(w),difference_closure=tuple(map(tuple,D)),
                lower=tuple(lower),upper=tuple(upper),intervals=tuple(zip(lower,upper)),work=work,
                scope='exact individual extrema on ALL full retained legal rank edges; '
                      'simultaneous attainment of all extrema is not claimed')


def uniform_cap_defect(q,r,cap,*,max_work=30000000):
    """Exact minimum of the cubic defect on 0<=u_i<=cap, sum u=r-1.

    The relaxation is a capped simplex. Concavity in masses and in the
    ordered support gaps reduces its minimum to two endpoint blocks.
    """
    info=pair_energy_price(q,r);q,r=info['q'],info['r'];R=r-1
    if q<2 or type(cap) is not int or cap<1 or q*cap<R:
        raise ValueError('feasible positive uniform integer cap required')
    cap=min(cap,R);full,rest=divmod(R,cap);p=full+int(rest>0)
    if max_work is not None and (p+1)*p>max_work:
        return dict(status='UNKNOWN',defect=None,reason='endpoint support work budget')
    A=q*(r-1);best=None;witness=None;split=None
    for k in range(p+1):
        sites=list(range(k))+list(range(q-p+k,q));S=sum(sites);S2=sum(x*x for x in sites)
        distance=sum((2*j-p+1)*x for j,x in enumerate(sites))
        total=A*distance-r*(p*S2-S*S)
        rows=[];prefix=0
        for j,x in enumerate(sites):
            absolute=(2*j-p)*x+S-2*prefix
            squared=p*x*x-2*x*S+S2
            rows.append(A*absolute-r*squared);prefix+=x
        cost=cap*cap*total
        partial=max(range(p),key=lambda j:rows[j]) if rest else None
        if rest:cost-=cap*(cap-rest)*rows[partial]
        if best is None or cost<best:
            best=cost;u=[0]*q
            for j,x in enumerate(sites):u[x]=rest if j==partial else cap
            witness=tuple(u);split=k
    assert best>=0 and sum(witness)==R and max(witness)<=cap
    # sites are the increasing t-coordinate order, not the original queue
    # order. The map is queue0 -> site0, queue j>=1 -> site q-j.
    queue=tuple(witness[0] if j==0 else witness[q-j] for j in range(q))
    return dict(status='EXACT_CAPPED_SIMPLEX_DEFECT',defect=F(best,2*(r-2)),
                mass_profile_in_t_order=witness,queue_profile=queue,cap=cap,
                endpoint_split=split,occupied_sites=p,
                scope='exact minimum on the UNIFORM-cap relaxation, not on the full retained class')


def joint_queue_energy_bound(q,r,extras=(),**limits):
    q,r=sorted((q,r));extras=tuple(extras)
    intervals=joint_edge_intervals(q,r,extras,**limits)
    if intervals['status']!='EXACT_JOINT_EDGE_INTERVALS':
        return dict(status='UNKNOWN',energy_upper=None,reason=intervals['reason'])
    relaxation=uniform_cap_defect(q,r,max(intervals['upper']),max_work=limits.get('max_work',30000000))
    if relaxation['status']!='EXACT_CAPPED_SIMPLEX_DEFECT':
        return dict(status='UNKNOWN',energy_upper=None,reason=relaxation['reason'])
    pair=pair_energy_price(q,r)['energy_density']
    raw=pair-2*relaxation['defect']
    old=compatible_energy_ceiling(intervals['apery'])['ceiling']
    extra_upper=min([pair]+[extra_order_energy_credit(q,r,g)['upper'] for g in extras])
    best=min(raw,old,extra_upper)
    assert raw>=0 and best>=0
    return dict(status='PROVED_JOINT_QUEUE_ENERGY_UPPER',energy_upper=best,
                cubic_relaxation_upper=raw,old_green_upper=old,pair_upper=pair,
                old_shared_extra_upper=extra_upper,defect_lower=relaxation['defect'],
                intervals=intervals,cap_certificate=relaxation,
                scope='Q(x)<=N*energy_upper for ALL actual inputs holding the supplied orders; '
                      'prefix acquisition and comparisons/scans remain paid')


def symmetric_three_generator_family(q):
    """O(1)-arithmetic full-size upper for S=<q,2q-1,2q+1>, 4|q.

    Upper only; no matching lower or sorting runtime claim. The entry
    acquisition prefix is separate. Uniform q^4/12+O(q^3), versus the
    preceding Green envelope q^4/6+O(q^2).
    """
    if type(q) is not int or q<4 or q%4:
        raise ValueError('q>=4 divisible by4 required')
    r=2*q-1;p=q//2;A=q*(r-1)
    pair=pair_energy_price(q,r)['energy_density']
    T0=F(p*(p*p-1)*(2*A-r*p),12)
    Tmin=T0-q*(q-p)*(p*p//4)
    row_upper=F((p-1)*A*A,4*r)
    numerator_lower=16*Tmin-8*row_upper
    rough=pair-numerator_lower/(r-2)
    formula=F(4*q**6+16*q**5-81*q**4+168*q**3-148*q*q+56*q-12,
              12*(2*q-3)*(2*q-1))
    assert rough==formula
    old=F(q*(4*q**3-19*q+18),24)
    if q>=8:assert formula<old
    return dict(status='PROVED_GROWING_THREE_GENERATOR_ENERGY_UPPER',q=q,
                generators=(q,2*q-1,2*q+1),energy_upper=min(formula,old),
                rough_cubic_upper=formula,old_green_upper=old,
                numerator_lower=numerator_lower,
                scope='ALL N and ALL actually held entries; Q<=N*energy_upper; '
                      'no entry acquisition or comparisons/scans are omitted')
