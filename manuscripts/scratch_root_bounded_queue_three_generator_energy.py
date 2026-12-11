"""Uniform finite sandwich for <q,a*q-1,b*q+1>, with real cycle/source.

Scalar upper and cycle-density lower use O(1) exact arithmetic and no
state graph.  Parameter asymptotics require fixed a,b; finite formulas
remain valid without that restriction. Entry acquisition is separate.
"""
from fractions import Fraction as F
from scratch_root_coprime_pair_cubic_energy import queue_state,pair_energy_price
from scratch_root_deterministic_rank_state_cooling import moment,held_profile


def _parameters(q,a,b):
    if any(type(x) is not int for x in (q,a,b)) or q<2 or a<2 or b<1:
        raise ValueError('integers q>=2, a>=2, b>=1 required')
    return a*q-1,a+b,b*q+1


def _sum1(n):return n*(n-1)//2
def _sum2(n):return n*(n-1)*(2*n-1)//6


def scalar_energy_sandwich(q,a=2,b=2):
    r,C,g=_parameters(q,a,b);R=r-1;A=q*R
    pair=pair_energy_price(q,r)['energy_density']
    f,d=divmod(R,C);p=f+int(d>0)
    T0=F(p*(p*p-1)*(2*A-r*p),12)
    Tmin=T0-q*(q-p)*(p*p//4)
    row=F((p-1)*A*A,4*r)
    numerator=C*C*Tmin-(C*(C-d)*row if d else 0)
    upper=min(pair,pair-numerator/(r-2))
    # Independent lower: packed-capacity rank cycle, all residues once.
    full,tail=divmod(r,C)
    G=F((q*q-1)*(r*r-1),24)
    S=F(full*(full*full-1)*(2*q-full),12)
    row_tail=F(full*(full+1)*(3*q-2*full-1),6)
    M0=G-F(C*C*S+C*tail*row_tail,2)
    if full==0:
        density=pair
    else:
        Bsum=(r-q*C)*_sum1(full)+r*(_sum1(q)-_sum1(full))-q*(r-C)*(q-full)
        weighted=(r-q*C)*((q-full+1)*_sum1(full)+_sum2(full))
        weighted+=r*(q*(_sum1(q)-_sum1(full))-(_sum2(q)-_sum2(full)))
        weighted-=q*(r-C)*(q*(q-full)-(_sum1(q)-_sum1(full)))
        density=2*M0+F(2*weighted,q)-F(Bsum*(q+1),q)+F(q*q-1,6)
    assert 0<=density<=upper
    return dict(status='PROVED_THREE_GENERATOR_ENERGY_SANDWICH',q=q,a=a,b=b,
                generators=(q,r,g),capacity=C,cycle_density_lower=density,
                energy_density_upper=upper,packed_initial_moment=M0,
                leading_coefficient=F(a*a*b*b,12*C*C),
                scope='cycle_density<=intrinsic K(S)<=upper, ALL finite inputs Q<=N*upper; '
                      'leading asymptotic uses fixed a,b, prefix/comparisons/scans separate')


def packed_rank_cycle(q,a=2,b=2,*,max_work=1000000):
    r,C,g=_parameters(q,a,b)
    if max_work is not None and q*q>max_work:
        return dict(status='UNKNOWN',cycle=None,reason='compact cycle work budget')
    full,tail=divmod(r,C)
    z=[C]*full+([tail] if tail else [])
    z += [0]*(q-len(z))
    assert len(z)==q and sum(z)==r and max(z)<=C
    initial=queue_state(z,q,r);state=initial;edges=[];fee=0
    assert held_profile(initial,(q,r,g))
    order=tuple(range(full-1,-1,-1))+tuple(range(full,q))
    for j in order:
        assert z[j]>=1 and z[(j+1)%q]<C
        residue=j*r%q;raw=tuple(v+int(s==residue) for s,v in enumerate(state))
        assert held_profile(raw,(q,r,g))
        low=min(raw);after=tuple(v-low for v in raw)
        z[j]-=1;z[(j+1)%q]+=1
        assert after==queue_state(z,q,r)
        weight=moment(after);fee+=weight
        edges.append((state,residue,after,weight));state=after
    assert state==initial
    assert max(initial)<=C*q
    scalar=scalar_energy_sandwich(q,a,b)
    assert scalar['cycle_density_lower']==F(2*fee,q)
    assert scalar['packed_initial_moment']==moment(initial)
    return dict(status='EXACT_REAL_PACKED_RANK_CYCLE',initial_state=initial,
                cycle=tuple(edges),colors=tuple(edge[1] for edge in edges),
                length=q,fee=fee,energy_density=F(2*fee,q),height=max(initial),
                generators=(q,r,g))


def finite_packed_source(n,q,a=2,b=2,*,max_size=1000000,max_work=1000000):
    if type(n) is not int or n<1:raise ValueError('positive source length required')
    if n>max_size:return dict(status='UNKNOWN',input=None,reason='source size budget')
    cycle=packed_rank_cycle(q,a,b,max_work=max_work)
    if cycle['status']!='EXACT_REAL_PACKED_RANK_CYCLE':
        return dict(status='UNKNOWN',input=None,reason=cycle['reason'])
    initial=cycle['initial_state'];height=cycle['height'];L=max(0,n//q-height)
    scalar=scalar_energy_sandwich(q,a,b)
    if n<q*height:
        x=tuple(range(n))
        return dict(status='EXACT_ORDINARY_PACKED_SOURCE',input=x,Q=0,lower=F(0),
                    upper=n*scalar['energy_density_upper'],repeated_cycles=0,
                    bridge_length=q*height,energy_density=cycle['energy_density'])
    x=[None]*n;counts=[0]*q;key=0
    for site in range(q*height):
        if site//q<initial[site%q]:
            x[site]=key;key+=1;counts[site%q]+=1
    for _ in range(L):
        for residue in cycle['colors']:
            site=residue+q*counts[residue]
            assert site<n and x[site] is None
            x[site]=key;key+=1;counts[residue]+=1
    for site in range(n):
        if x[site] is None:x[site]=key;key+=1
    x=tuple(x);assert key==n and all(type(v) is int for v in x)
    assert all(x[i]<x[i+g] for g in cycle['generators'] for i in range(n-g))
    Q=sum((i-v)**2 for i,v in enumerate(x));lower=2*L*cycle['fee']
    assert lower<=Q<=n*scalar['energy_density_upper']
    return dict(status='EXACT_ORDINARY_PACKED_SOURCE',input=x,Q=Q,lower=F(lower),
                upper=n*scalar['energy_density_upper'],repeated_cycles=L,
                bridge_length=q*height,energy_density=cycle['energy_density'])


def symmetric_closed_cycle_density(q):
    if type(q) is not int or q<4 or q%2:
        raise ValueError('even q>=4 required')
    density=F(2*q**4-2*q**3+5*q*q-10*q+8,24)
    assert density==scalar_energy_sandwich(q,2,2)['cycle_density_lower']
    return density
