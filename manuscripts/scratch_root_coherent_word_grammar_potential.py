"""An all-word paid rank-separation grammar and exact distance envelope.

Free rank-separated splits and inverse matching passes define references
that genuinely follow the SAME complete gap word. Greedy inverse-mask
selection is exact; the state count may be large, so work limits return
UNKNOWN, never an unproved numerical certificate. No Lean claim.
"""
from functools import lru_cache
from scratch_root_parameter_free_resonance_connector import inversion_count


def standardize(x):
    ranks={a:i for i,a in enumerate(sorted(x))}
    if len(ranks)!=len(x):raise ValueError('distinct keys required')
    return tuple(ranks[a] for a in x)


def distance(x,y):
    if len(x)!=len(y):raise ValueError('same size required')
    pos=[0]*len(y)
    for i,r in enumerate(y):pos[r]=i
    return inversion_count([x[i] for i in pos])


def cross_count(x,h):
    # The selected left keys are exactly x[:h]; their rank sum measures
    # inversions against the complementary right set, independent of order.
    return sum(x[:h])-h*(h-1)//2


def matching_pass(x,g):
    n=len(x)
    if not n//2<=g<n or 2*g<n:raise ValueError('matching-sized pass required')
    a=list(x);mask=0
    for i in range(n-g):
        if a[i]>a[i+g]:a[i],a[i+g]=a[i+g],a[i];mask|=1<<i
    return tuple(a),mask


class StateLimit(Exception):pass


def grammar_envelope(x,word,state_limit=200000):
    """Exact min_y [W_word(y)+d_K(x,y)] over the explicit reference grammar.

    Includes a reference witness and its actual fee, never uses the actual
    Shellsort fee of x to define the bound. Word may be incomplete, have
    repetitions, arbitrary order, or vacuous local gaps. Terminal reference
    is identity; arbitrary actual outputs retain Inv(output) as a refund.
    """
    x=tuple(x);word=tuple(word)
    if sorted(x)!=list(range(len(x))) or not x:
        raise ValueError('nonempty rank permutation required')
    if any(not isinstance(g,int) or g<1 for g in word):raise ValueError('positive integer gaps required')
    if not isinstance(state_limit,int) or state_limit<1:raise ValueError('positive state limit required')
    used=0;free=0;roots=0;skips=0;T=len(word)

    @lru_cache(None)
    def solve(a,t):
        nonlocal used,free,roots,skips
        used+=1
        if used>state_limit:raise StateLimit
        n=len(a)
        if n==1 or t==T:
            y=tuple(range(n));return inversion_count(a),y,0,('terminal',)
        g=word[t]
        if g>=n:
            skips+=1;v,y,r,_=solve(a,t+1);return v,y,r,('skip',g)
        # Identity is an explicit reference and gives a finite starting cap.
        best=inversion_count(a);witness=tuple(range(n));ref_fee=0;choice=('identity',)
        for h in range(1,n):
            L=standardize(a[:h]);R=standardize(a[h:])
            vL,yL,rL,_=solve(L,t);vR,yR,rR,_=solve(R,t)
            value=cross_count(a,h)+vL+vR;free+=1
            if value<best:
                best=value;witness=yL+tuple(h+b for b in yR)
                ref_fee=rL+rR;choice=('free_split',h)
        if 2*g>=n:
            after,mask=matching_pass(a,g);fee=mask.bit_count()
            for h in range(max(1,n-g),min(g,n-1)+1):
                L=standardize(after[:h]);R=standardize(after[h:])
                vL,yL,rL,_=solve(L,t+1);vR,yR,rR,_=solve(R,t+1)
                value=fee+cross_count(after,h)+vL+vR;roots+=1
                if value<best:
                    y=list(yL+tuple(h+b for b in yR))
                    for i in range(n-g):
                        if mask>>i&1:y[i],y[i+g]=y[i+g],y[i]
                    best=value;witness=tuple(y);ref_fee=fee+rL+rR
                    choice=('matching_root',g,h,mask)
        return best,witness,ref_fee,choice
    try:value,witness,ref_fee,choice=solve(x,0)
    except StateLimit:
        return dict(status='UNKNOWN',value=None,reference=None,state_limit=state_limit,
                    explored=used,reason='exact grammar state budget exceeded; no guessed bound')
    except RecursionError:
        return dict(status='UNKNOWN',value=None,reference=None,state_limit=state_limit,
                    explored=used,reason='interpreter recursion budget exceeded; no guessed bound')
    d=distance(x,witness)
    assert value==ref_fee+d and 0<=value<=inversion_count(x)
    return dict(status='EXACT_GRAMMAR_ENVELOPE',value=value,reference=witness,
                reference_moves=ref_fee,distance=d,choice=choice,states=used,
                free_split_candidates=free,matching_root_candidates=roots,
                vacuous_skips=skips,word=word,
                scope='all-word structural upper; no final asymptotic bound')


def sparse_word(n):
    """A concrete coherent hierarchy used as a positive full-word calibration.

    Every word ends in 1 and sorts arbitrary inputs; the linearithmic bound
    proved here is for its reference class / distance envelope, not worst case.
    """
    if not isinstance(n,int) or n<1:raise ValueError('positive integer size required')
    L=n.bit_length()-1
    return tuple(3*(1<<j) for j in range(L-2,-1,-1))+( (1,) if L else () )


def binary_forest(n):
    result=[];s=0
    for j in range(n.bit_length()-1,-1,-1):
        m=1<<j
        if n&m:result.append((s,m));s+=m
    return tuple(result)


def sparse_components(n,stage=0):
    Q=sparse_word(n)
    if not isinstance(stage,int) or not 0<=stage<=len(Q):raise ValueError('invalid stage')
    blocks=list(binary_forest(n))
    for g in Q[:stage]:
        new=[]
        for s,m in blocks:
            if m>1 and g<m:
                expected=1 if m==2 else 3*m//4
                assert g==expected
                new.extend(((s,m//2),(s+m//2,m//2)))
            else:new.append((s,m))
        blocks=new
    return tuple(blocks)


def sparse_network(x):
    """Recursive root matching, then two children. Analysis network only."""
    a=list(x);n=len(a)
    if n<1 or n&(n-1):raise ValueError('dyadic nonempty block required')
    if len(set(a))!=n:raise ValueError('distinct keys required')
    if n==1:return tuple(a),0,(0,)
    h=n//2;g=1 if n==2 else 3*n//4
    after,mask=matching_pass(a,g)
    L,wL,yL=sparse_network(after[:h]);R,wR,yR=sparse_network(after[h:])
    # Greedy min-plus minimizer: children are rank standardized, then their
    # reference rank intervals are restored and the SAME root mask inverted.
    z=list(yL+tuple(h+b for b in yR))
    for i in range(n-g):
        if mask>>i&1:z[i],z[i+g]=z[i+g],z[i]
    return L+R,mask.bit_count()+wL+wR,tuple(z)


def sparse_forest_potential(x,stage=0):
    """Exact coherent-forest envelope in O(n log(n+1)) ordinary arithmetic.

    The greedy network does not replace complete Shellsort execution. It
    evaluates the distance envelope and yields an explicit full reference.
    """
    x=tuple(x);n=len(x)
    if sorted(x)!=list(range(n)) or not n:raise ValueError('nonempty rank permutation required')
    Q=sparse_word(n);blocks=sparse_components(n,stage)
    network=[];ref=[];fee=0
    for s,m in blocks:
        part=x[s:s+m]
        out,w,y=sparse_network(part)
        network.extend(out);ref.extend(s+b for b in y);fee+=w
    network=tuple(network);ref=tuple(ref)
    value=fee+inversion_count(network)
    assert value==fee+distance(x,ref)
    B=sum(n-g for g in Q[stage:])
    return dict(status='EXACT_COHERENT_FOREST_ENVELOPE',value=value,
                reference=ref,reference_moves=fee,distance=distance(x,ref),
                network_output=network,network_moves=fee,components=blocks,
                word=Q[stage:],scans=B,stage=stage,
                scope='full actual word potential; no worst-case NlogN claim')


def sparse_bits(n):
    if n<1 or n&(n-1):raise ValueError('dyadic size required')
    if n==1:return 0
    r=n.bit_length()-1
    return n*(r+1)//4


def decode_sparse(n,code):
    """Bijective inverse-template encoding; all bits are independent."""
    B=sparse_bits(n)
    if not isinstance(code,int) or not 0<=code<(1<<B):raise ValueError('invalid template code')
    if n==1:return (0,)
    h=n//2;b=sparse_bits(h);m=1 if n==2 else n//4
    left=decode_sparse(h,code&((1<<b)-1));code>>=b
    right=decode_sparse(h,code&((1<<b)-1));code>>=b
    assert code<(1<<m)
    a=list(left+tuple(h+r for r in right));g=n-m
    for i in range(m):
        if code>>i&1:a[i],a[i+g]=a[i+g],a[i]
    return tuple(a)
