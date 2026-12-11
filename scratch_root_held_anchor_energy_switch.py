"""Exact finite Q envelope for a held anchor and paid analysis-frame switches.

The word is fixed independently of input. Selecting analysis frames only
changes a proof certificate. No extra passes or free acquisition are used.
No file writes; search budgets return UNKNOWN without a partial bound.
"""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from scratch_root_nested_atom_rank_transport import universal_atom_caps
from scratch_root_crt_paid_acquisition import sorted_pass_upper


def _s1(n): return n*(n-1)//2
def _s2(n): return n*(n-1)*(2*n-1)//6


def maximum_sorted_Q(n, m):
    """Exact max squared displacement over ALL m-sorted length-n inputs."""
    if type(n) is not int or n<0 or type(m) is not int or m<1:
        raise ValueError('nonnegative length and positive held gap required')
    rows,tail=divmod(n,m)
    def group(start,count,length,a,b):
        r1=_s1(start+count)-_s1(start)
        r2=_s2(start+count)-_s2(start)
        v1=a*r1+b*count
        v2=a*a*r2+2*a*b*r1+b*b*count
        return (length*v2+2*(m-1)*_s1(length)*v1
                +(m-1)**2*_s2(length)*count)
    base=group(0,tail,rows+1,rows+2,-rows*(m-1)-tail+1)
    base+=group(tail,m-tail,rows,rows+1,-rows*(m-1))
    h=(m-1)//2;u=min(tail,m-tail);v=min(u,h)
    s1=lambda k:k*(k+1)//2
    s2=lambda k:k*(k+1)*(2*k+1)//6
    correction=m*s1(v)-2*s2(v)+u*(m*(h-v)-2*(s1(h)-s1(v)))
    value=base+rows*(rows+1)*correction
    assert value>=0 and value%2==0 and value<=n*(n*n-1)//3
    return value


def centroid_block_witness(n,m,*,max_size=1000000):
    value=maximum_sorted_Q(n,m)
    if n>max_size:
        return dict(status='UNKNOWN',input=None,reason='ordinary witness size budget')
    lengths={r:(n-1-r)//m+1 for r in range(min(n,m))}
    order=tuple(sorted(lengths,key=lambda r:2*r+m*(lengths[r]-1),reverse=True))
    x=[None]*n;key=0
    for r in order:
        for site in range(r,n,m):x[site]=key;key+=1
    assert key==n
    assert sum((i-v)**2 for i,v in enumerate(x))==value
    return dict(status='EXACT_ALL_INPUT_ANCHOR_Q_EXTREMIZER',input=tuple(x),
                Q=value,residue_order=order)


def held_anchor_atom_cap(n,anchor,frame):
    if (type(n) is not int or n<1 or type(anchor) is not int or anchor<1
            or type(frame) is not int or frame<1 or anchor%frame):
        raise ValueError('positive length and frame|anchor required')
    rows,tail=divmod(n,frame);m=anchor//frame
    Q=tail*maximum_sorted_Q(rows+1,m)+(frame-tail)*maximum_sorted_Q(rows,m)
    return frame*(Q//2)


def _divisors(g):
    small=[];large=[]
    for d in range(1,isqrt(g)+1):
        if g%d==0:
            small.append(d)
            if d*d!=g:large.append(g//d)
    return tuple(small+large[::-1])


def retained_frame_word_bound(n,word,*,max_size=5000,max_passes=80,max_work=2000000):
    word=tuple(word)
    if type(n) is not int or n<1 or any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('positive length and legal fixed gaps required')
    unknown=lambda reason:dict(status='UNKNOWN',moves_upper=None,reason=reason)
    if n>max_size or len(word)>max_passes:
        return unknown('finite retained-envelope budget')
    if not word:
        return dict(status='PROVED_RETAINED_FRAME_WORD_BOUND',moves_upper=F(0),
                    comparisons_upper=F(0),scans=0,total_upper=F(0),
                    raw_frame_upper=F(0),retained_pass_upper=0,frame_path=(),work=0)
    held=[False]*n;held[0]=True;work=0
    cache={}
    def cap(frame):
        nonlocal work
        if frame>=n:return (0,None)
        if frame in cache:return cache[frame]
        best=universal_atom_caps(n,frame)['energy'];anchor=None
        for q in range(frame,n,frame):
            work+=1
            if max_work is not None and work>max_work:raise RuntimeError('work budget')
            if held[q]:
                value=held_anchor_atom_cap(n,q,frame)
                if value<best:best=value;anchor=q
        cache[frame]=(best,anchor)
        return cache[frame]
    try:
        frames=_divisors(word[0])
        dp={e:(F(cap(e)[0],word[0]),(e,)) for e in frames}
        retained_passes=0
        previous=None
        for t,g in enumerate(word):
            # This bound uses the true retained closure BEFORE the pass.
            individual=universal_atom_caps(n,g)['inversions']
            for q in range(1,n):
                work+=1
                if max_work is not None and work>max_work:raise RuntimeError('work budget')
                if held[q]:individual=min(individual,sorted_pass_upper(n,g,q//gcd(q,g)))
            retained_passes+=individual
            if previous is not None:
                nxt={}
                aa,bb=F(1,previous),F(1,g)
                for f in _divisors(g):
                    cf=cap(f)[0];best=None
                    for e,(price,path) in dp.items():
                        z=lcm(e,f);cz=cap(z)[0]
                        reserve=min(cf,universal_atom_caps(n,f)['energy']-universal_atom_caps(n,z)['energy'])
                        switch=min(bb*cf,max(F(0),bb-aa)*cz+bb*reserve)
                        cand=(price+switch,path+(f,))
                        if best is None or cand[0]<best[0]:best=cand
                        work+=1
                        if max_work is not None and work>max_work:raise RuntimeError('work budget')
                    nxt[f]=best
                dp=nxt
            # One ordinary pass acquires this positive additive closure;
            # it remains available after future nondivisor passes.
            for value in range(g,n):
                if held[value-g]:held[value]=True
            cache={};previous=g
        raw,path=min(dp.values(),key=lambda z:z[0])
    except RuntimeError:
        return unknown('retained frame work budget')
    W=min(raw,F(retained_passes),F(universal_atom_caps(n,1)['inversions']))
    scans=sum(n-g for g in word)
    return dict(status='PROVED_RETAINED_FRAME_WORD_BOUND',moves_upper=W,
                comparisons_upper=W+scans,scans=scans,total_upper=2*W+2*scans,
                raw_frame_upper=raw,retained_pass_upper=retained_passes,
                frame_path=path,work=work,
                scope='ALL original inputs for this fixed word; only certified '
                      'anchor envelopes/switch relaxations optimized, not exact cost')
