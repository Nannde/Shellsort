"""Ordinary finite extremizers approaching the universal coarsening ratio.

Periodic rank blocks are proof witnesses, not new input-adaptive schedules.
Bounds are uniform and finite; expanded inputs have explicit budgets.
No writes. Earlier registered implementations are imported read-only.
"""
from fractions import Fraction as F
from math import gcd
from scratch_root_quantitative_coarsening import coarsening_factor


def sharp_source_parameters(ratio, block_length=None):
    if type(ratio) is not int or ratio<2:
        raise ValueError('integer coarsening ratio >=2 required')
    m=ratio;L=2*m+1 if block_length is None else block_length
    if type(L) is not int or L<3 or L%2!=1 or gcd(m,L)!=1:
        raise ValueError('odd block length >=3 coprime to ratio required')
    h=(L-1)//2;P=m*L;D=(m+1)*h
    beta=F(m*(L*L-1),6);alpha=F((m+1)**2*(L*L-1),24)
    k=coarsening_factor(m)
    assert alpha==k*beta
    assert P*alpha<=D**3 and P*beta<=D**3
    return dict(status='PROVED_SHARP_COARSENING_PARAMETERS',ratio=m,block_length=L,
                period=P,displacement=D,factor=k,coarse_density=alpha,
                fine_density=beta,remainder_upper=50*D**3,
                coarse_error=9*D**3,fine_error=5*D**3,
                scope='all finite n witness bounds; limiting ratio equals the '
                      'optimal universal coarsening factor')


def sharp_coarsening_source(n,ratio,block_length=None,*,max_size=1000000,
                            max_work=3000000):
    if type(n) is not int or n<1:
        raise ValueError('positive ordinary source length required')
    data=sharp_source_parameters(ratio,block_length)
    if n>max_size or (max_work is not None and n*max(1,n.bit_length())>max_work):
        return dict(status='UNKNOWN',input=None,reason='ordinary source expansion budget')
    m,L,P,D=data['ratio'],data['block_length'],data['period'],data['displacement']
    core=(n//P)*P
    if core==0:
        return dict(status='EXACT_FINITE_SHARP_COARSENING_SOURCE',input=tuple(range(n)),
                    raw_core=(),core_length=0,block_counts={},fine_moves=0,
                    fine_comparisons=max(n-m,0),fine_scans=max(n-m,0),
                    coarse_energy=F(0),fine_energy=F(0),remainder=F(0),parameters=data)
    # p_(jL+k)=jL+(m+1)(L-1)/2-mk; p modP is a permutation.
    profile=[None]*P;offsets=[]
    for a in range(P):
        j,k=divmod(a,L);p=j*L+D-m*k;r=p%P;t=p//P
        assert profile[r] is None
        profile[r]=a-P*t;offsets.append(t)
    assert sum(offsets)==0
    raw=tuple(profile[i%P]+P*(i//P) for i in range(core))
    assert len(set(raw))==core and all(abs(v-i)<=D for i,v in enumerate(raw))
    ranks={v:j for j,v in enumerate(sorted(raw))}
    x=tuple(ranks[v] for v in raw)+tuple(range(core,n))
    # Each surviving numeric block lies in one fine atom, in reverse order.
    counts={}
    for a in raw:
        j=a//L;counts[j]=counts.get(j,0)+1
    moves=sum(c*(c-1)//2 for c in counts.values())
    first_blocks=sum(sum(raw[i]//L==raw[r]//L for i in range(r,core,m))
                     for r in range(m))
    comparisons=moves+n-first_blocks
    fine=m*sum(c*(c*c-1)//6 for c in counts.values())
    coarse=F(sum((i-v)**2 for i,v in enumerate(x)),2)
    remainder=coarse-data['factor']*fine
    assert 0<=remainder<=data['remainder_upper']
    assert abs(coarse-n*data['coarse_density'])<=data['coarse_error']
    assert abs(fine-n*data['fine_density'])<=data['fine_error']
    return dict(status='EXACT_FINITE_SHARP_COARSENING_SOURCE',input=x,raw_core=raw,
                core_length=core,block_counts=counts,fine_moves=moves,
                fine_comparisons=comparisons,fine_scans=max(n-m,0),
                coarse_energy=coarse,fine_energy=F(fine),remainder=remainder,
                parameters=data)


def lifted_sharp_source(n,coarse,fine,block_length=None,*,max_size=1000000,
                        max_work=3000000):
    if (type(n) is not int or n<1 or type(coarse) is not int or coarse<1
            or type(fine) is not int or fine<=coarse or fine%coarse):
        raise ValueError('positive n and proper nested divisors required')
    if n>max_size or (max_work is not None and n*max(1,n.bit_length())>max_work):
        return dict(status='UNKNOWN',input=None,reason='lifted source expansion budget')
    data=sharp_source_parameters(fine//coarse,block_length)
    x=[None]*n;offset=0;Ec=Ef=F(0)
    for r in range(min(n,coarse)):
        sites=list(range(r,n,coarse))
        part=sharp_coarsening_source(len(sites),fine//coarse,block_length,
                                      max_size=max_size,max_work=max_work)
        assert part['status']=='EXACT_FINITE_SHARP_COARSENING_SOURCE'
        for p,v in zip(sites,part['input']):x[p]=offset+v
        offset+=len(sites)
        Ec+=coarse*part['coarse_energy'];Ef+=coarse*part['fine_energy']
    assert offset==n
    return dict(status='EXACT_LIFTED_SHARP_COARSENING_SOURCE',input=tuple(x),
                coarse_energy=Ec,fine_energy=Ef,remainder=Ec-data['factor']*Ef,
                parameters=data,
                scope='one ordinary input for arbitrary n, unequal coarse chains; '
                      'limiting sharpness fixes coarse/fine then lets n grow')
