"""Sharp centered two-frame local-rank discrepancy from ONE held anchor.

All inequalities use the same actual rank cuts. The ordinary source attains
the pointwise constant, not an independently summed total energy maximum.
"""
from fractions import Fraction as F
from math import gcd,lcm
from scratch_root_held_anchor_energy_switch import held_anchor_atom_cap
from scratch_root_anchor_residue_transport import floor_surd_plus


def centered_error_parameters(q,e,f):
    if any(type(v) is not int or v<1 for v in (q,e,f)):
        raise ValueError('positive quotient anchor and frames required')
    if gcd(q,e)!=1 or gcd(q,f)!=1:
        raise ValueError('quotient anchor must be coprime to BOTH frames')
    g=gcd(e,f);L=lcm(e,f)
    error=F((q-1)*(e+f-2*g),2)
    assert error.denominator==1
    return dict(status='PROVED_SHARP_CENTERED_RANK_DISCREPANCY',quotient_anchor=q,
                old_quotient=e,new_quotient=f,common_divisor=g,period=L,
                error_per_key=int(error),source_length=q*L+1,
                scope='ALL finite q-sorted ordinary inputs, pointwise bound; '
                      'one explicit ordinary input attains either sign at a named key')


def centered_transport_cap(n,anchor,frame,*,coarse_cap=None):
    if any(type(v) is not int or v<1 for v in (n,anchor,frame)):
        raise ValueError('positive n, held anchor and frame required')
    h=gcd(anchor,frame);q=anchor//h;m=frame//h
    params=centered_error_parameters(q,1,m);error=params['error_per_key']
    A=F(held_anchor_atom_cap(n,anchor,h)) if coarse_cap is None else F(coarse_cap)
    if A<0:raise ValueError('nonnegative PROVED coarse energy cap required')
    V=F(h*n*error*error,2)
    upper=floor_surd_plus((A+V)/m,4*A*V/(m*m))
    lower=None
    if coarse_cap is None:
        lower=0 if A<=V else -floor_surd_plus(-(A+V)/m,4*A*V/(m*m))
    return dict(status='PROVED_CENTERED_ANCHOR_TRANSPORT',n=n,anchor=anchor,
                frame=frame,common_frame=h,quotient_anchor=q,quotient_frame=m,
                per_key_error=error,coarse_cap=A,error_energy=V,energy_upper=upper,
                centroid_source_lower=lower,
                scope='ALL genuinely anchor-sorted inputs; half the536 error and '
                      'one quarter its squared error budget; custom coarse_cap is a premise')


def sharp_discrepancy_source(q,e,f,sign=1,*,max_size=1000000,max_work=3000000):
    data=centered_error_parameters(q,e,f)
    if type(sign) is not int or sign not in (-1,1):raise ValueError('sign must be -1 or +1')
    n=data['source_length'];L=data['period'];g=data['common_divisor']
    if n>max_size or (max_work is not None and n*max(1,n.bit_length())>max_work):
        return dict(status='UNKNOWN',input=None,reason='sharp ordinary source expansion budget')
    # H_min has residues (e-g,0); H_max has residues (0,f-g).
    E=e//g;G=f//g
    wmin=g*G*((-pow(G,-1,E))%E) if E>1 else 0
    wmax=g*E*((-pow(E,-1,G))%G) if G>1 else 0
    target=wmin if sign==1 else wmax
    invq=pow(q,-1,L) if L>1 else 0
    cuts=[L]
    for r in range(1,q):
        p=(-r*invq)%L
        cuts.append((target+1+p)%L)
    sites=[r+q*j for r in range(q) for j in range(cuts[r])]
    key=q*L;tau=len(sites)
    x=[None]*n
    for value,i in enumerate(sorted(sites)):x[i]=value
    x[key]=tau
    value=tau+1
    for i in range(n):
        if x[i] is None:x[i]=value;value+=1
    assert value==n and all(x[i]<x[i+q] for i in range(n-q))
    def local_displacement(d):
        r=key%d;vals=x[r::d]
        rank=sum(v<x[key] for v in vals)
        return key//d-rank
    error=e*local_displacement(e)-f*local_displacement(f)
    assert error==sign*data['error_per_key']
    return dict(status='EXACT_SHARP_CENTERED_DISCREPANCY_SOURCE',input=tuple(x),
                key_position=key,key_rank=tau,old_displacement=local_displacement(e),
                new_displacement=local_displacement(f),signed_error=error,cuts=tuple(cuts),
                parameters=data)


def lifted_discrepancy_source(anchor,old_frame,new_frame,sign=1,*,max_size=1000000,
                              max_work=3000000):
    if any(type(v) is not int or v<1 for v in (anchor,old_frame,new_frame)):
        raise ValueError('positive physical anchor and frames required')
    h=gcd(anchor,old_frame)
    if gcd(anchor,new_frame)!=h:raise ValueError('same common anchor divisor required')
    q=anchor//h;e=old_frame//h;f=new_frame//h
    params=centered_error_parameters(q,e,f);n=h*(params['source_length']-1)+1
    if n>max_size or (max_work is not None and n*max(1,n.bit_length())>max_work):
        return dict(status='UNKNOWN',input=None,reason='physical lifted source expansion budget')
    part=sharp_discrepancy_source(q,e,f,sign,max_size=max_size,max_work=max_work)
    assert part['status']=='EXACT_SHARP_CENTERED_DISCREPANCY_SOURCE'
    x=[None]*n;offset=0
    for r in range(min(h,n)):
        sites=list(range(r,n,h));vals=part['input'] if r==0 else tuple(range(len(sites)))
        for i,v in zip(sites,vals):x[i]=offset+v
        offset+=len(sites)
    assert offset==n and all(x[i]<x[i+anchor] for i in range(n-anchor))
    return dict(status='EXACT_LIFTED_CENTERED_DISCREPANCY_SOURCE',input=tuple(x),
                key_position=h*part['key_position'],common_frame=h,
                parameters=params,signed_error=part['signed_error'])
