"""Whole-history binary rank-energy support, with signed refunds kept jointly.

Extends273's actual paired-edge action to arbitrary local energies at ANY
checkpoint. The maximum is over one ordinary input, not stage-wise extrema.
No writes. No claim that the unrestricted Shellsort optimum is solved.
"""
from fractions import Fraction as F


def _exact(value):
    if type(value) is not int and not isinstance(value,F):
        raise ValueError('exact integer/rational coefficient required')
    return F(value)


def _terms(terms,T):
    out=[]
    for term in terms:
        if len(term)!=3:raise ValueError('energy term=(checkpoint,frame,coefficient)')
        t,d,a=term
        if type(t) is not int or not 0<=t<=T or type(d) is not int or d<1:
            raise ValueError('valid checkpoint and positive energy frame required')
        out.append((t,d,_exact(a)))
    return tuple(out)


def nearest_odd(edge,frame):
    if type(frame) is not int or frame<1 or frame%2==0:
        raise ValueError('positive odd frame required')
    return (edge+(frame-1)//2)//frame


def edge_step(edge,gap):
    if type(gap) is not int or gap<1:raise ValueError('positive gap required')
    if gap%2==0:return edge,0
    d=nearest_odd(edge,gap)
    return (-1 if d%2 else 1)*(edge-gap*d),abs(d)


def local_energy_fee(edge,frame):
    if type(frame) is not int or frame<1:raise ValueError('positive frame required')
    if frame%2==0:return 0
    v=nearest_odd(edge,frame)
    return frame*v*v


def trajectory_profile(radius,word,energy_terms=(),*,move_coefficient=1,
                       max_work=3000000):
    word=tuple(word);terms=_terms(energy_terms,len(word));alpha=_exact(move_coefficient)
    if type(radius) is not int or radius<0 or any(type(g) is not int or g<1 for g in word):
        raise ValueError('nonnegative radius and positive gap word required')
    if max_work is not None and (radius+1)*(len(word)+len(terms)+1)>max_work:
        return dict(status='UNKNOWN',profile=None,reason='shared profile work budget')
    by_time=[[] for _ in range(len(word)+1)]
    for t,d,a in terms:by_time[t].append((d,a))
    ans=[]
    for k in range(radius+1):
        e=k;value=F(0)
        for t in range(len(word)+1):
            for d,a in by_time[t]:value+=a*local_energy_fee(e,d)
            if t<len(word):
                e,w=edge_step(e,word[t]);value+=alpha*w
        ans.append(value)
    assert ans[0]==0
    return dict(status='EXACT_SHARED_BINARY_TRAJECTORY_PROFILE',profile=tuple(ans),
                word=word,energy_terms=terms,move_coefficient=alpha,
                scope='paired occupation on ONE original rank path; signed checkpoint terms retained')


def maximizing_template(n,j,*,max_size=1000000):
    if type(n) is not int or n<1 or type(j) is not int or not 0<=j<=n//2:
        raise ValueError('positive n and feasible excursion depth required')
    if n>max_size:return dict(status='UNKNOWN',input=None,reason='ordinary template expansion budget')
    m=n//2
    labels=(-1,)*j+(1,-1)*(m-j)+(1,)*j+(1,)*(n%2)
    A=iter(a for a,s in enumerate(labels) if s==1)
    B=iter(a for a,s in enumerate(labels) if s==-1)
    x=tuple(next(A) if i%2==0 else next(B) for i in range(n))
    return dict(status='EXACT_ORDINARY_BINARY_TEMPLATE',input=x,excursion_depth=j)


def signed_history_maximum(n,word,energy_terms=(),*,move_coefficient=1,
                           held_odd=None,max_size=1000000,max_work=3000000,
                           include_witness=True):
    word=tuple(word);terms=_terms(energy_terms,len(word))
    if type(n) is not int or n<1 or any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('positive n and legal fixed word required')
    if held_odd is not None and (type(held_odd) is not int or held_odd<1 or held_odd%2==0):
        raise ValueError('optional positive held odd gap required')
    m=n//2;radius=m if held_odd is None else min(m,(held_odd-1)//2)
    if n>max_size:
        return dict(status='UNKNOWN',maximum=None,input=None,reason='finite profile size budget')
    data=trajectory_profile(radius,word,terms,move_coefficient=move_coefficient,max_work=max_work)
    if data['status']=='UNKNOWN':
        return dict(status='UNKNOWN',maximum=None,input=None,reason=data['reason'])
    P=data['profile'];prefix=F(0);best=F(0);arg=0
    for j in range(1,radius+1):
        prefix+=P[j];value=prefix+(m-j)*P[j]
        if value>best:best=value;arg=j
    witness=None
    if include_witness:
        witness=maximizing_template(n,arg,max_size=max_size)['input']
        assert witness is not None
    return dict(status='EXACT_BINARY_SIGNED_HISTORY_MAXIMUM',maximum=best,
                input=witness,excursion_depth=arg,profile=P,entry_held=(2,held_odd),
                word=word,energy_terms=terms,move_coefficient=_exact(move_coefficient),
                scope='exact finite maximum on ALL ordinary 2-sorted entries (and held odd order if given); '
                      'no independent checkpoint or per-position maximization')


def proof_frame_refund(edge,gap,frame):
    if type(gap) is not int or type(frame) is not int or gap<1 or frame<1 or gap%frame:
        raise ValueError('positive actual gap and dividing proof frame required')
    e,w=edge_step(edge,gap)
    bill=F(local_energy_fee(edge,frame)-local_energy_fee(e,frame),gap)
    refund=bill-w
    assert refund>=0 and refund.denominator==1
    return dict(status='EXACT_BINARY_LOCAL_RANK_EXCESS',edge_after=e,paired_moves=w,
                paired_energy_bill=bill,paired_rank_excess=refund)


def abel_energy_terms(word,frames):
    word=tuple(word);frames=tuple(frames)
    if len(word)!=len(frames) or any(type(g) is not int or type(d) is not int
                                    or g<1 or d<1 or g%d for g,d in zip(word,frames)):
        raise ValueError('one dividing positive proof frame per actual pass required')
    # Adjacent +/- terms are left explicit: the joint evaluator combines
    # them on the SAME trajectory, including all negative endpoints.
    return tuple(term for t,(g,d) in enumerate(zip(word,frames))
                 for term in ((t,d,F(1,g)),(t+1,d,F(-1,g))))


def intrinsic_signed_support(held_odd,word,energy_terms=(),*,move_coefficient=1,
                             max_radius=100000,max_work=3000000):
    word=tuple(word)
    if type(held_odd) is not int or held_odd<1 or held_odd%2==0:
        raise ValueError('positive held odd gap required')
    radius=(held_odd-1)//2
    if radius>max_radius:return dict(status='UNKNOWN',density=None,reason='intrinsic radius budget')
    data=trajectory_profile(radius,word,energy_terms,move_coefficient=move_coefficient,max_work=max_work)
    if data['status']=='UNKNOWN':return dict(status='UNKNOWN',density=None,reason=data['reason'])
    P=data['profile'];k=max(range(radius+1),key=lambda i:P[i])
    return dict(status='EXACT_INTRINSIC_SIGNED_BINARY_SUPPORT',density=P[k]/2,
                critical_edge=k,profile=P,bridge_pairs=k,
                critical_prefix_loss=sum((P[k]-P[j] for j in range(1,k+1)),F(0)),
                odd_endpoint_loss=P[k]/2,
                scope='sup over ALL finite true Fix(2,held_odd) inputs of objective/N; '
                      'ALL-N upper and an explicit ordinary repeated-edge source')


def lifted_signed_history_maximum(n,scale,word,energy_terms=(),*,move_coefficient=1,
                                  held_odd=None,max_size=1000000,max_work=3000000,
                                  include_witness=True):
    word=tuple(word);terms=_terms(energy_terms,len(word));alpha=_exact(move_coefficient)
    if type(n) is not int or n<1 or type(scale) is not int or scale<1:
        raise ValueError('positive n and physical scale required')
    if any(type(g) is not int or not 1<=scale*g<n for g in word):
        raise ValueError('scaled actual word must be legal on the ORIGINAL array')
    if n>max_size:return dict(status='UNKNOWN',maximum=None,input=None,reason='physical lift size budget')
    work=n*(len(word)+len(terms)+1)
    if max_work is not None and work>max_work:
        return dict(status='UNKNOWN',maximum=None,input=None,reason='physical lift work budget')
    rows,tail=divmod(n,scale);total=F(0);pieces={};local_terms=tuple((t,d,a*scale) for t,d,a in terms)
    # Empty physical chains are omitted; unequal nonempty chains have TWO lengths.
    for length,count in ((rows+1,tail),(rows,scale-tail)):
        if not count or not length:continue
        # Large quotient gaps are genuinely vacuous on short chains; delete them
        # and remap checkpoint indices without losing requested energy terms.
        local_word=tuple(g for g in word if g<length)
        cut=[0]
        for g in word:cut.append(cut[-1]+int(g<length))
        remapped=tuple((cut[t],d,a) for t,d,a in local_terms)
        z=signed_history_maximum(length,local_word,remapped,move_coefficient=alpha,
                held_odd=held_odd,max_size=max_size,max_work=max_work,include_witness=include_witness)
        if z['status']=='UNKNOWN':
            return dict(status='UNKNOWN',maximum=None,input=None,reason='local profile budget')
        total+=count*z['maximum'];pieces[length]=z
    x=None
    if include_witness:
        x=[None]*n;offset=0
        for r in range(min(scale,n)):
            sites=list(range(r,n,scale));z=pieces[len(sites)]
            for i,v in zip(sites,z['input']):x[i]=offset+v
            offset+=len(sites)
        assert offset==n;x=tuple(x)
    scans=sum(n-scale*g for g in word)
    result=dict(status='EXACT_DIVISOR_LIFTED_SIGNED_HISTORY',maximum=total,input=x,
                scale=scale,word=tuple(scale*g for g in word),energy_terms=terms,
                local_certificates=pieces,scans=scans,
                entry_held=(2*scale,None if held_odd is None else held_odd*scale),
                scope='ONE ordinary input attains the joint objective over ALL actual '
                      '2*scale-sorted entries; all future gaps/energy frames are scale multiples; '
                      'global comparison/scans not assumed block additive')
    if not terms and alpha==1:
        result.update(moves_maximum=total,comparisons_upper=total+scans,total_upper=2*total+2*scans)
    return result


def first_binary_phase_maximum(n,scale,suffix,*,max_size=1000000,max_work=3000000,
                                include_witness=True):
    """Exact ORIGINAL-input moves for first2H then any whole H-multiple word.

    Reversing each2H-chain of the SAME suffix attainer pays the complete
    first-pass maximum. No retained-entry acquisition is treated as free.
    This phase sorts the whole input only if H1 and the suffix includes1.
    """
    if type(n) is not int or n<1 or type(scale) is not int or scale<1:
        raise ValueError('positive n and physical scale required')
    suffix=tuple(suffix)
    tail=lifted_signed_history_maximum(n,scale,suffix,max_size=max_size,
                max_work=max_work,include_witness=include_witness)
    if tail['status']=='UNKNOWN':
        return dict(status='UNKNOWN',moves_maximum=None,input=None,reason=tail['reason'])
    g=2*scale;rows,rem=divmod(n,g)
    U=rem*(rows+1)*rows//2+(g-rem)*rows*(rows-1)//2
    x=None
    if include_witness:
        x=list(tail['input'])
        for r in range(min(g,n)):
            vals=x[r::g]
            for p,v in zip(range(r,n,g),reversed(vals)):x[p]=v
        x=tuple(x)
    W=U+tail['moves_maximum'];prefix_scans=max(0,n-g);tail_scans=tail['scans']
    actual=((g,) if g<n else ())+tail['word']
    return dict(status='EXACT_FIRST_BINARY_PHASE_ORIGINAL_MOVES',moves_maximum=W,
                input=x,first_move_maximum=U,suffix_move_maximum=tail['moves_maximum'],
                word=actual,scans=prefix_scans+tail_scans,
                comparisons_lower=W,comparisons_upper=W+tail_scans,
                total_lower=2*W+prefix_scans+tail_scans,
                total_upper=2*W+prefix_scans+2*tail_scans,
                sorts_all_inputs=1 in actual,
                scope='exact ORIGINAL-input move maximum and one common actual attainer; '
                      'first-pass key comparisons capped by U, every scan fully paid; '
                      'a binary phase is not automatically a full sorter when scale>1')
