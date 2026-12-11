"""Held-anchor local-rank transport across nondividing residue atoms.

Pure proof helpers. No input-dependent gap selection, no file writes.
Finite scalar bounds use exact rational/surd arithmetic, not floats.
"""
from fractions import Fraction as F
from math import gcd,isqrt,lcm
from scratch_root_held_anchor_energy_switch import (
    held_anchor_atom_cap,centroid_block_witness,maximum_sorted_Q,_divisors,
)
from scratch_root_nested_atom_rank_transport import universal_atom_caps
from scratch_root_quantitative_coarsening import (
    coarsening_factor,absorption_switch_bound,joint_crt_frame_word_bound,
)
from scratch_root_crt_tensor_rank_budget import tensor_rank_budget


def floor_surd_plus(s,r):
    """Exact floor(s+sqrt(r)) for rational s and nonnegative rational r."""
    s=F(s);r=F(r)
    if r<0:raise ValueError('nonnegative radicand required')
    t=isqrt(r.numerator//r.denominator)
    a=s.numerator//s.denominator+t
    return a+int(r>=(a+1-s)**2)


def anchor_transport_cap(n,anchor,frame,*,coarse_cap=None):
    if any(type(v) is not int or v<1 for v in (n,anchor,frame)):
        raise ValueError('positive length, held anchor and frame required')
    h=gcd(anchor,frame);q=anchor//h;m=frame//h
    A=F(held_anchor_atom_cap(n,anchor,h)) if coarse_cap is None else F(coarse_cap)
    if A<0:raise ValueError('nonnegative proved coarse cap required')
    error=(q-1)*(m-1);V=F(h*n*error*error,2)
    upper=floor_surd_plus((A+V)/m,4*A*V/(m*m))
    lower=0 if A<=V else -floor_surd_plus(-(A+V)/m,4*A*V/(m*m))
    return dict(status='PROVED_HELD_ANCHOR_RESIDUE_TRANSPORT',n=n,anchor=anchor,
                frame=frame,common_frame=h,quotient_anchor=q,quotient_frame=m,
                per_key_error=error,coarse_cap=A,error_energy=V,
                energy_upper=upper,centroid_source_lower=lower,
                lower_requires_default_coarse_cap=coarse_cap is not None,
                leading_cubic_coefficient=F(anchor-h,12*anchor*frame),
                scope='upper for ALL anchor-sorted inputs; lower is attained-or-exceeded '
                      'by lifted centroid source only when coarse_cap is the exact default')


def anchor_transport_source(n,anchor,frame,*,max_size=1000000,max_work=3000000):
    data=anchor_transport_cap(n,anchor,frame)
    if n>max_size or (max_work is not None and n*max(1,n.bit_length())>max_work):
        return dict(status='UNKNOWN',input=None,reason='ordinary centroid lift expansion budget')
    h=data['common_frame'];q=data['quotient_anchor'];x=[None]*n;offset=0
    for r in range(min(h,n)):
        sites=list(range(r,n,h));part=centroid_block_witness(len(sites),q,max_size=max_size)
        assert part['status']=='EXACT_ALL_INPUT_ANCHOR_Q_EXTREMIZER'
        for i,v in zip(sites,part['input']):x[i]=offset+v
        offset+=len(sites)
    assert offset==n
    return dict(status='EXACT_HELD_ANCHOR_TRANSPORT_SOURCE',input=tuple(x),certificate=data)


def transport_frame_word_bound(n,word,*,templates=((2,),(3,),(2,3),(3,4),(2,5)),
                               max_size=1000,max_passes=80,max_work=3000000):
    """Adds nondividing anchor transport to534's FULL-word proof.

    The baseline bound is retained; new caps enter its same-price-switch
    argument. The selected frame path changes analysis, never actual gaps.
    """
    word=tuple(word)
    if type(n) is not int or n<1 or any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('positive length and legal fixed gaps required')
    unknown=lambda why:dict(status='UNKNOWN',moves_upper=None,reason=why)
    if n>max_size or len(word)>max_passes:return unknown('transport frame size/pass budget')
    info=tuple(tensor_rank_budget(tuple(ms)) for ms in templates)
    baseline=joint_crt_frame_word_bound(n,word,templates=templates,max_size=max_size,
                                        max_passes=max_passes,max_work=max_work)
    if baseline['status']=='UNKNOWN':return unknown('baseline: '+baseline['reason'])
    if not word:
        return dict(status='PROVED_ANCHOR_TRANSPORT_WORD_BOUND',moves_upper=F(0),
                    comparisons_upper=F(0),scans=0,total_upper=F(0),raw_frame_upper=F(0),
                    frame_path=(),previous_upper=F(0),transport_improvements=0,work=0)
    held=[False]*n;held[0]=True;cache={};global_cache=None;work=0;improvements=0
    def tick():
        nonlocal work
        work+=1
        if max_work is not None and work>max_work:raise RuntimeError('work')
    def known(gens,scale=1):return all(scale*g>=n or held[scale*g] for g in gens)
    def global_cap():
        nonlocal global_cache
        if global_cache is not None:return global_cache
        value=F(universal_atom_caps(n,1)['energy'])
        for q in range(1,n):
            tick()
            if held[q]:value=min(value,F(maximum_sorted_Q(n,q),2))
        for z in info:
            tick()
            if known(z['generators']):value=min(value,F(n,2)*z['energy_density_upper'])
        global_cache=value;return value
    def cap(d):
        nonlocal improvements
        if d>=n:return F(0)
        if d in cache:return cache[d]
        best=min(F(universal_atom_caps(n,d)['energy']),global_cap()/coarsening_factor(d))
        for q in range(d,n,d):
            tick()
            if held[q]:best=min(best,F(held_anchor_atom_cap(n,q,d)))
        for z in info:
            tick()
            if known(z['generators'],d):best=min(best,F(d*n,2)*z['energy_density_upper'])
        # h=gcd(q,d)<d makes all recursive proof dependencies acyclic.
        for q in range(1,n):
            tick()
            if not held[q]:continue
            h=gcd(q,d)
            if h==d:continue
            value=anchor_transport_cap(n,q,d,coarse_cap=cap(h))['energy_upper']
            if value<best:best=F(value);improvements+=1
        cache[d]=best;return best
    try:
        dp={e:(cap(e)/word[0],(e,)) for e in _divisors(word[0])};previous=None
        for g in word:
            if previous is not None:
                nxt={}
                for f in _divisors(g):
                    cf=cap(f);best=None
                    for e,(price,path) in dp.items():
                        z=lcm(e,f)
                        change=absorption_switch_bound(F(1,previous),F(1,g),e,f,cf,cap(z),n)
                        candidate=(price+change,path+(f,));tick()
                        if best is None or candidate[0]<best[0]:best=candidate
                    nxt[f]=best
                dp=nxt
            for v in range(g,n):
                if held[v-g]:held[v]=True
            cache={};global_cache=None;previous=g
        raw,path=min(dp.values(),key=lambda z:z[0])
    except RuntimeError:return unknown('transport frame work budget')
    W=min(raw,baseline['moves_upper']);scans=sum(n-g for g in word)
    return dict(status='PROVED_ANCHOR_TRANSPORT_WORD_BOUND',moves_upper=W,
                comparisons_upper=W+scans,scans=scans,total_upper=2*W+2*scans,
                raw_frame_upper=raw,frame_path=path,previous_upper=baseline['moves_upper'],
                transport_improvements=improvements,work=work+baseline['work'],
                scope='ALL original inputs, SAME fixed word and fully paid scans; '
                      'finite certificate, not exact worst cost or new global order')
