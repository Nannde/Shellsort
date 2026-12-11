"""Fixed dyadic-priority macro tail and explicit calibration/atom obstruction.

No writes. A linear bound on isolated translated D_K one-child components
is NOT an all-input upper: explicit residue atoms give quadratic moves.
New not Lean-verified. Comparisons/scans are explicitly separate.
"""
from fractions import Fraction as F
from math import comb


def dyadic_priority_offsets(H,*,max_passes=100000):
    if type(H) is not int or H<1:raise ValueError('Positive integer H required')
    if type(max_passes) is not int or max_passes<0:raise ValueError('Nonnegative pass limit required')
    if H>max_passes:return dict(status='UNKNOWN',reason='explicit word length limit')
    M=1<<(H-1).bit_length()
    order=tuple(p-1 for s in range(M.bit_length()-1,-1,-1)
                for p in range(1<<s,M+1,1<<(s+1)) if p<=H)
    assert len(order)==H and len(set(order))==H
    return dict(status='exact_word',offsets=order,
                scope='Decreasing v2(d+1), ties numeric ascending. ALL offsets0..H-1; actual gaps H+d')


def translated_child_cost(H,start,K,*,max_passes=100000):
    if any(type(v) is not int for v in (start,K)) or not 0<=start<=H or not 0<=K<=H-start:
        raise ValueError('Color interval inside0..H required')
    word=dyadic_priority_offsets(H,max_passes=max_passes)
    if word['status']=='UNKNOWN':return word
    initial=K;paid=0;events=[];last_power=None
    for c in word['offsets']:
        if not start<=c<start+K:continue
        local=c-start;fee=K-local
        J=max(K-2*local-1,2*local-K,0)
        power=(c+1)&-(c+1)
        if last_power is not None:assert power<last_power
        assert fee<=power
        events.append((start,K,c,fee,J,power));paid+=fee
        if K-2*local-1>0:start+=2*local+1
        K=J;last_power=power
    assert K==0 and paid<=(3*initial-2 if initial else 0)
    return dict(status='exact_source_component',actualMoves=paid,events=tuple(events),
                linearUpper=(3*initial-2 if initial else 0),
                scope='ONE isolated translated D_K component with consecutive actual color interval; not arbitrary numeric input')


def isolated_translated_child_input(H,start,K):
    if any(type(v) is not int for v in (H,start,K)) or H<1 or not 1<=K<=H-start or start<0:
        raise ValueError('Nonempty translated D_K color interval required')
    a=[None]*(2*H);base=H-K
    for i in range(K):a[i]=base+2*K-1-2*i;a[H+start+i]=base+2*K-2-2*i
    low=iter(range(base));high=iter(range(H+K,2*H))
    for i in range(H):
        if a[i] is None:a[i]=next(low)
    for j in range(H,2*H):
        if a[j] is None:a[j]=next(high)
    return tuple(a)


def residue_atom_embed(H,stride,offset,base_values,*,max_entries=100000):
    """Literal ANY numeric macro input embedded in one residue-pair atom.

    Real left positions q*u/right offsets q*v+r,0<=r<q. Dummy left
    ranks are below ALL participants, dummy right ranks above ALL.
    Only real colors r+q*d can move; their full-word restriction is
    exactly the base macro process, for ANY order/repetitions.
    """
    x=tuple(base_values)
    if any(type(v) is not int for v in (H,stride,offset)) or H<1 or stride<1 or not 0<=offset<stride:
        raise ValueError('Positive H/stride and offset0..stride-1 required')
    if not x or len(x)%2 or any(type(v) is not int for v in x) or len(set(x))!=len(x):
        raise ValueError('Even nonempty distinct integer numeric base input required')
    m=len(x)//2
    if stride*(m-1)+offset>=H:raise ValueError('Participant positions must fit the actual macro band')
    if type(max_entries) is not int or max_entries<0:raise ValueError('Nonnegative entry limit required')
    if 2*H>max_entries:return dict(status='UNKNOWN',reason='explicit numeric input length limit')
    rank={v:k for k,v in enumerate(sorted(x))};a=[None]*(2*H);base=H-m
    for u in range(m):
        a[stride*u]=base+rank[x[u]];a[H+stride*u+offset]=base+rank[x[m+u]]
    low=iter(range(base));high=iter(range(H+m,2*H))
    for i in range(H):
        if a[i] is None:a[i]=next(low)
    for j in range(H,2*H):
        if a[j] is None:a[j]=next(high)
    return dict(status='exact_numeric_atom_embedding',values=tuple(a),participantWidth=m,
                realColorMap=tuple(offset+stride*d for d in range(m)),
                scope='ANY base macro numeric input, ANY parent band word; literal restriction transfer ONLY, no smaller-gap/retained-stride-order or general full-schedule claim')


def ascending_residue_atom_input(H,stride=2,*,max_entries=100000):
    if type(H) is not int or H<1 or type(stride) is not int or stride<2 or stride%2:
        raise ValueError('Positive H and positive EVEN stride>=2 required')
    if type(max_entries) is not int or max_entries<0:raise ValueError('Nonnegative entry limit required')
    if 2*H>max_entries:return dict(status='UNKNOWN',reason='explicit numeric input length limit')
    m=(H-1)//stride+1;base=H-m;a=[None]*(2*H)
    for u in range(m):
        a[stride*u]=base+2*m-1-2*u
        a[H+stride*u]=base+2*m-2-2*u
    low=iter(range(base));high=iter(range(H+m,2*H))
    for i in range(H):
        if a[i] is None:a[i]=next(low)
    for j in range(H,2*H):
        if a[j] is None:a[j]=next(high)
    return dict(status='exact_numeric_witness',values=tuple(a),participantWidth=m,
                activeOffsets=tuple(stride*u for u in range(m)),
                actualMoves=m*(m+1)//2,
                scope='Dyadic-priority FULLmacro tail; selected residue atom literal ascending D_m, other physical gates permanently inert. Not a retained-stride-sorted entrance')


def random_prefix_then_dyadic_on_D(H,k):
    if any(type(v) is not int for v in (H,k)) or H<1 or not 0<=k<=H:
        raise ValueError('Positive H and prefix length0..H required')
    residual=F(H-k,k+1)
    # Child-empty and child-nonempty cases both safely bounded by3R.
    return dict(status='proved_source_only_upper',actualExpectedMovesUpper=H+2*residual,
                keyComparisonsEveryWord=H*(H+1)//2,
                scope='Explicit D_H, uniform ordered first k colors, then remaining dyadic-priority order; entire paid prefix included. Not ALL-input linear bound')


def random_prefix_then_dyadic_on_atom(H,k,stride=2,*,max_terms=100000):
    if any(type(v) is not int for v in (H,k,stride)) or H<1 or not 0<=k<=H or stride<2 or stride%2:
        raise ValueError('Positive H/even stride and prefix length0..H required')
    m=(H-1)//stride+1
    if type(max_terms) is not int or max_terms<0:raise ValueError('Nonnegative sum limit required')
    if m-1>max_terms:return dict(status='UNKNOWN',reason='explicit residual second-moment sum limit')
    den=comb(H,k)
    survival=lambda r:F(comb(H-r,k),den) if H-r>=k else F(0)
    er=sum((survival(r) for r in range(1,m+1)),F(0))
    excess=sum(((r-1)*survival(r) for r in range(2,m+1)),F(0))
    total=m+excess;tail=er+excess;prefix=m-er
    assert total==prefix+tail
    return dict(status='exact_stated_atom_and_word_law',participantWidth=m,
                expectedResidualWidth=er,actualExpectedPrefixMoves=prefix,
                actualExpectedTailMoves=tail,actualExpectedTotalMoves=total,
                excessOverUniformFullWord=excess,keyComparisonsEveryWord=H*(H+1)//2,
                scope='Residue-atom D_m witness, uniform ordered k GLOBAL colors then remaining dyadic priority. Tail restricted to its actual atom is ASCENDING; no ALL-schedules lower')
