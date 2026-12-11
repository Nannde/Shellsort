"""All-parameter cubic dual for the exact intrinsic energy of Fix(q,r).

No file writes. Scalar price is O(1) arithmetic, no rank graph enumeration.
State/edge certificates keep exact rationals, support huge heights, and
return UNKNOWN without a partial value when explicit budgets are exceeded.
"""
from fractions import Fraction as F
from math import gcd
from scratch_root_deterministic_rank_state_cooling import moment


def pair_energy_price(q,r):
    if type(q) is not int or type(r) is not int or min(q,r)<1 or gcd(q,r)!=1:
        raise ValueError('coprime positive gaps required')
    q,r=sorted((q,r))
    kappa=F((q*q-1)*(r-1)**2,12)
    return dict(status='PROVED_EXACT_INTRINSIC_PAIR_ENERGY',q=q,r=r,
                energy_density=kappa,rank_moment_cycle_price=kappa/2,
                scope='sup over ALL finite Fix(q,r) ordinary inputs of Q/n; '
                      'ALL-n bound Q<=n*density; acquisition not included')


def cubic_potential(a,r):
    a=tuple(a);q=len(a)
    if not q:raise ValueError('nonempty boundary vector required')
    if q==1:return F(0)
    if r<=q or gcd(q,r)!=1 or any(type(v) is not int or v<0 for v in a):
        raise ValueError('nonnegative counts with coprime 2<=q<r required')
    bs=[j+q*v for j,v in enumerate(a)];bar=F(sum(bs),q)
    return F(moment(a),2)+sum((b-bar)**3 for b in bs)/(6*q*(r-2))


def queue_state(z,q,r):
    z=tuple(z)
    if len(z)!=q or sum(z)!=r or any(type(v) is not int or v<0 for v in z):
        raise ValueError('q nonnegative queue masses summing to r required')
    pair_energy_price(q,r)
    if not q<r:raise ValueError('ordered q<r required')
    if q==1:return (0,)
    bs=[0];running=0
    for j in range(1,q):
        running+=z[j];bs.append(j*r-q*running)
    a=[0]*q
    for j,b in enumerate(bs):
        residue=j*r%q
        assert (b-residue)%q==0
        a[residue]=(b-residue)//q
    least=min(a)
    return tuple(v-least for v in a)


def pair_edge_certificate(a,residue,r,*,max_cells=1000000):
    a=tuple(a);q=len(a)
    info=pair_energy_price(q,r)
    if info['q']!=q or not q<r or not 0<=residue<q or any(type(v) is not int or v<0 for v in a):
        raise ValueError('ordered pair, nonnegative q counts and valid residue required')
    if max_cells is not None and q*(q-1)//2>max_cells:
        return dict(status='UNKNOWN',slack=None,reason='pair-product budget')
    bs=[j+q*v for j,v in enumerate(a)]
    labels=[(residue+j*r)%q for j in range(q)]
    masses=[]
    for j in range(q):
        value=r+bs[labels[(j-1)%q]]-bs[labels[j]]
        if value<0 or value%q:raise ValueError('state does not hold r-order')
        masses.append(value//q)
    if masses[0]<1:raise ValueError('next rank residue is not eligible')
    after=list(a);after[residue]+=1;least=min(after);after=tuple(v-least for v in after)
    H0=cubic_potential(a,r);H1=cubic_potential(after,r)
    rho=info['rank_moment_cycle_price']
    if q==1:
        return dict(status='EXACT_CUBIC_PAIR_EDGE',queues=tuple(masses),next_state=after,
                    price=rho,slack=F(0),potential_before=H0,potential_after=H1,weight=0)
    masses[0]-=1
    t=[-F(q-1,2)]+[F(q+1,2)-j for j in range(1,q)]
    product=F(0)
    for h in range(q):
        for k in range(h+1,q):
            distance=abs(t[h]-t[k])
            coefficient=distance*((r-1)*q-r*distance)
            assert coefficient>0
            product+=F(masses[h]*masses[k]*coefficient,2*(r-2))
    slack=rho+H1-H0-moment(after)
    assert slack==product>=0
    return dict(status='EXACT_CUBIC_PAIR_EDGE',queues=tuple(masses),next_state=after,
                price=rho,slack=slack,potential_before=H0,potential_after=H1,weight=moment(after))


def critical_pair_cycle(q,r,*,max_work=1000000):
    info=pair_energy_price(q,r)
    q,r=info['q'],info['r']
    if max_work is not None and q*q>max_work:
        return dict(status='UNKNOWN',cycle=None,reason='cycle construction budget')
    if q==1:
        return dict(status='EXACT_TIGHT_PAIR_CYCLE',cycle=(((0,),0,(0,),0),),
                    length=1,fee=0,mean=F(0))
    z=[r]+[0]*(q-1);start=queue_state(z,q,r);a=start;edges=[];fee=0
    for j in range(q):
        residue=j*r%q;after=list(a);after[residue]+=1;least=min(after)
        after=tuple(v-least for v in after)
        z[j]-=1;z[(j+1)%q]+=1
        assert after==queue_state(z,q,r)
        weight=moment(after)
        assert weight==info['rank_moment_cycle_price']+cubic_potential(after,r)-cubic_potential(a,r)
        edges.append((a,residue,after,weight))
        fee+=weight;a=after
    assert a==start and F(fee,q)==info['rank_moment_cycle_price']
    return dict(status='EXACT_TIGHT_PAIR_CYCLE',cycle=tuple(edges),length=q,fee=fee,mean=F(fee,q))


def affine_pair_source(n,q,r,*,max_size=1000000):
    info=pair_energy_price(q,r);q,r=info['q'],info['r']
    if type(n) is not int or n<1:raise ValueError('positive input length required')
    if n>max_size:return dict(status='UNKNOWN',input=None,reason='source size budget')
    if q==1:return dict(status='EXACT_ORDINARY_PAIR_SOURCE',input=tuple(range(n)),Q=0,
                        density=F(0),lower=F(0),upper=F(0),bulk_guard=1)
    inv=pow(r,-1,q);C=(r-1)*(q-1)//2
    assert 2*C==(r-1)*(q-1)
    raw=tuple(i-(r-1)*((i*inv)%q)+C for i in range(n))
    assert len(set(raw))==n
    rank={v:j for j,v in enumerate(sorted(raw))};x=tuple(rank[v] for v in raw)
    assert all(x[i]<x[i+q] for i in range(n-q))
    assert all(x[i]<x[i+r] for i in range(n-r))
    Q=sum((i-v)**2 for i,v in enumerate(x));B=q+C;kappa=info['energy_density']
    assert all(x[i]==raw[i] for i in range(2*B,n-2*B))
    lower=max(0,n-4*B-2*q)*kappa
    assert lower<=Q<=n*kappa
    return dict(status='EXACT_ORDINARY_PAIR_SOURCE',input=x,Q=Q,density=kappa,
                lower=lower,upper=n*kappa,bulk_guard=B)


def actual_pair_energy(x,q,r):
    x=tuple(x);n=len(x);info=pair_energy_price(q,r);q,r=info['q'],info['r']
    if tuple(sorted(x))!=tuple(range(n)):raise ValueError('ordinary rank permutation required')
    if not all(x[i]<x[i+g] for g in (q,r) for i in range(n-g)):
        raise ValueError('entry does not hold both orders')
    Q=sum((i-v)**2 for i,v in enumerate(x))
    assert Q<=n*info['energy_density']
    return dict(status='EXACT_ACTUAL_PAIR_ENERGY',Q=Q,upper=n*info['energy_density'],
                intrinsic_density=info['energy_density'],slack=n*info['energy_density']-Q)


def multigenerator_defect_price(graph,r,*,max_cycle_work=5000000,max_cells=1500000):
    """Exact joint correction on a COMPLETE retained graph containing q,r.

    Not an assertion that every sampled subgraph is the whole entry class.
    The negative-weight maximum cycle certificate is also a minimum-defect
    certificate; all weights are scaled to exact integers.
    """
    from scratch_root_anchored_rank_transfer import certify_cycle_price
    if graph.get('status')!='exact':return dict(status='UNKNOWN',price=None,reason='full graph unavailable')
    q=graph['q'];info=pair_energy_price(q,r)
    if not 2<=q<r or graph['apery'][r%q]>r:
        raise ValueError('graph must retain the specified ordered coprime pair')
    scale=2*(r-2);edges=[]
    for u,v,residue,_ in graph['edges']:
        edge=pair_edge_certificate(graph['states'][u],residue,r,max_cells=None)
        assert edge['next_state']==graph['states'][v]
        scaled=scale*edge['slack'];assert scaled.denominator==1
        edges.append((u,v,residue,-int(scaled)))
    weighted=dict(graph);weighted['edges']=edges
    cert=certify_cycle_price(weighted,max_cycle_work=max_cycle_work,max_cells=max_cells)
    if cert['status']!='exact':return dict(status='UNKNOWN',price=None,reason=cert['reason'])
    minimum=-F(cert['mean'])/scale;price=info['energy_density']-2*minimum
    assert minimum>=0 and price>=0
    return dict(status='EXACT_MULTIGENERATOR_DEFECT_PRICE',price=price,
                pair_price=info['energy_density'],minimum_defect_mean=minimum,
                negative_scaled_defect_certificate=cert,scale=scale,
                scope='exact intrinsic Q/n for the supplied COMPLETE retained graph')


def extra_order_energy_credit(q,r,g):
    """One shared analytic credit for an actually held hole gap.

    Credits for different g must NOT be added: they remove the same class
    of zero-defect cycles. Acquisition of the extra order is not free.
    """
    info=pair_energy_price(q,r);q,r=info['q'],info['r']
    if type(g) is not int or g<1:raise ValueError('positive extra order required')
    if q==1 or g>=r*((g*pow(r,-1,q))%q):
        return dict(status='REDUNDANT_PAIR_ORDER',credit=F(0),upper=info['energy_density'])
    credit=F(r-q,r-2)
    assert credit>0 and info['energy_density']>=credit
    return dict(status='PROVED_SHARED_EXTRA_ORDER_CREDIT',credit=credit,
                upper=info['energy_density']-credit,
                scope='ALL finite inputs holding q,r,g; one joint credit only, not additive over g')
