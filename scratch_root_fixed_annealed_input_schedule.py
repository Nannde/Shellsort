"""Certificates for fixed all-N words via periodic annealing and INPUT means.

The mathematical canonical merger minimizes the exact joint uniform-Fix
move mean over the ENTIRE finite annealing support. The bounded selector
below never replaces that definition with a sampled seed. It can return
UNKNOWN; certificate formulas do not require enumerating enormous inputs.
"""
from fractions import Fraction
from itertools import combinations,product
from math import comb,isqrt
from scratch_root_periodic_odd_gap_annealing import temperatures,pratt_below

BASE_CAP=1<<256


def arity(cap):
    if cap<3:raise ValueError('cap >=3 required')
    b=(cap-1).bit_length()-1
    return 1<<isqrt(b)


def cap_path(N,base_cap=BASE_CAP):
    if N<1 or base_cap<2:raise ValueError('positive size and base >=2 required')
    rows=[];n=N
    while n>base_cap:
        b=(n-1).bit_length()-1;s=isqrt(b);k=1<<s;c=(n+k-1)//k
        assert (c-1).bit_length()-1==b-s
        rows.append(dict(cap=n,b=b,s=s,k=k,child=c))
        n=c
    return dict(rows=rows,base=n)


def merger_certificate(cap,max_bits=16384):
    if cap<1:raise ValueError('positive cap required')
    if cap<=BASE_CAP:return dict(status='BASE_CASE',word=(1,) if cap>1 else ())
    if cap.bit_length()>max_bits:
        return dict(status='UNKNOWN',reason='integer-work budget',values=None)
    b=(cap-1).bit_length()-1;s=isqrt(b);k=1<<s
    ts=temperatures(cap,k);clean=pratt_below(256*k*k,cap)
    L=len(ts);P=len(clean)
    assert ts and L<=129*(b+1) and P<=4*b
    pair=[]
    for m in [cap,cap-1]:
        B=m.bit_length();M=73728*k**3*B;H=M+k
        T=(k-1)*H*H;R=Fraction(k*m*m*(m-1),(m+1)**12)
        assert k**8<=m and m>=8*H and T+R<=m
        pair.append(dict(size=m,M=M,H=H,tail_upper=T,rare_upper=R))
    D=128*L+4*P+1
    # E_INPUT W <=2*m*D for the ONE canonical joint mean minimizer.
    coefficient=4*D+2*(L+P)
    assert coefficient==514*L+18*P+4
    assert coefficient<=66400*(b+1)
    return dict(status='PROVED_FIXED_WORD_MEAN_UPPER',cap=cap,k=k,b=b,
                high_passes=L,cleanup_passes=P,passes=L+P,
                selected_W_per_size_upper=2*D,total_per_size_upper=coefficient,
                size_pair=pair,
                scope='canonical EXACT joint INPUT-mean selector; no sample selection')


def global_certificate(N):
    if N<1:raise ValueError('positive size required')
    b=max(0,(N-1).bit_length()-1);S=isqrt(b)
    return dict(status='PROVED_FIXED_SCHEDULE_INPUT_MEAN_UPPER',N=N,
                expected_total_upper=N*((BASE_CAP+1)+66400*(S+2)**3),
                passes_upper=1+133*(S+2)**3,
                definition='W + actual key C + deterministic scans',
                synthesis='offline finite exact minimization; no efficient synthesis claim')


def literal(array,word):
    x=list(array);W=C=B=0
    for g in word:
        if not isinstance(g,int) or g<=0:raise ValueError('positive integer gaps required')
        for i in range(g,len(x)):
            B+=1;value=x[i];j=i
            while j>=g:
                C+=1
                if x[j-g]<value:break
                x[j]=x[j-g];j-=g;W+=1
            x[j]=value
    assert W<=C<=W+B
    return tuple(x),W,C,B


def fix_count(m,k):
    if not 2<=k<=m:raise ValueError('2<=k<=size required')
    ell=[(m+k-1-r)//k for r in range(k)]
    left=m;answer=1
    for n in ell:answer*=comb(left,n);left-=n
    return answer


def fix_inputs(m,k):
    ell=[(m+k-1-r)//k for r in range(k)]
    x=[None]*m
    def recurse(r,remaining):
        if r==k:
            assert not remaining
            yield tuple(x);return
        for group in combinations(remaining,ell[r]):
            chosen=set(group)
            for j,value in enumerate(group):x[r+k*j]=value
            yield from recurse(r+1,tuple(v for v in remaining if v not in chosen))
    yield from recurse(0,tuple(range(m)))


def exact_fix_means(m,k,word,max_inputs=200000):
    if m>64 or fix_count(m,k)>max_inputs:
        return dict(status='UNKNOWN',reason='exact INPUT enumeration budget',values=None)
    total=[0,0,0];count=0
    for x in fix_inputs(m,k):
        out,*fee=literal(x,word)
        if out!=tuple(range(m)):raise ValueError('word is not a complete merger')
        total=[a+b for a,b in zip(total,fee)];count+=1
    assert count==fix_count(m,k)
    return dict(status='EXACT',W=Fraction(total[0],count),C=Fraction(total[1],count),
                scans=Fraction(total[2],count),inputs=count)


def bounded_joint_selector(cap,k,candidates,max_inputs=200000,max_words=10000):
    """Exact finite provided-set minimizer; identifies its selection scope."""
    if not 2<=k<cap:raise ValueError('arity must work for BOTH cap sizes')
    if cap>64:
        return dict(status='UNKNOWN',reason='exact INPUT enumeration budget',word=None)
    best=None;count=0;rows=[]
    for candidate in candidates:
        if count>=max_words:
            return dict(status='UNKNOWN',reason='candidate budget',word=None)
        word=tuple(candidate)
        if not word or any(g<1 or g>=cap for g in word):raise ValueError('illegal cap word')
        values=[exact_fix_means(m,k,word,max_inputs) for m in [cap,cap-1]]
        if any(v['status']!='EXACT' for v in values):
            return dict(status='UNKNOWN',reason='exact INPUT enumeration budget',word=None)
        objective=values[0]['W']/cap+values[1]['W']/(cap-1)
        item=(objective,word)
        if best is None or item<best[0]:best=(item,values)
        rows.append(objective);count+=1
    if best is None:raise ValueError('nonempty finite candidate support required')
    return dict(status='EXACT_FINITE_SELECTION',word=best[0][1],objective=best[0][0],
                values=best[1],candidate_mean_objective=sum(rows,Fraction(0))/len(rows),
                candidates=count,
                scope='provided finite set; asymptotic theorem uses ENTIRE annealing support')


def annealing_support(cap,k):
    """Complete finite support iterator; not sampled or fitted to input."""
    ts=temperatures(cap,k)
    if not ts:yield pratt_below(cap);return
    ranges=[range(h|1,2*h,2) for h in ts]
    clean=pratt_below(256*k*k,cap)
    for prefix in product(*ranges):yield prefix+clean


def canonical_merger_bounded(cap,max_words=10000,max_inputs=200000):
    if cap<1:raise ValueError('positive cap required')
    if cap<=BASE_CAP:return dict(status='BASE_CASE',word=(1,) if cap>1 else ())
    # A large-instance UNKNOWN is intentional: the theorem defines an exact
    # finite minimizer; its synthesis time is not a sorting-time theorem.
    return bounded_joint_selector(cap,arity(cap),annealing_support(cap,arity(cap)),
                                  max_inputs,max_words)
