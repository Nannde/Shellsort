"""A fixed dyadic connector for heterogeneous resonant macro blocks.

The positive source-class theorem uses 418's central pass and 307's
whole-word rank Lipschitz theorem. It is NOT a generic q-sorted theorem.
Reference distance is a certificate, not an efficiently computed optimizer.
"""


def connector(H):
    if not isinstance(H,int) or H<1:
        raise ValueError('positive integer macro half-width required')
    return tuple(H+(1<<j) for j in range((H-1).bit_length()-1,-1,-1))


def reference(blocks,N=None):
    """blocks=(q,t), q power of two (including 1), t positive.

    Both physical halves have consecutive blocks of lengths t*q; the
    two sides of each block share one disjoint consecutive rank interval.
    A higher ascending tail allows ANY N>=2*H, without probability padding.
    """
    blocks=tuple(blocks)
    if not blocks:raise ValueError('nonempty block portfolio required')
    if any(not isinstance(q,int) or q<1 or q&(q-1) or
           not isinstance(t,int) or t<1 for q,t in blocks):
        raise ValueError('dyadic q and positive t required')
    H=sum(q*t for q,t in blocks)
    if N is None:N=2*H
    if not isinstance(N,int) or N<2*H:raise ValueError('N>=2H required')
    left=[];right=[];base=0
    for q,t in blocks:
        left.extend(base+2*t*(q-1-r)+u for u in range(t) for r in range(q))
        right.extend(base+2*t*(q-1-r)+u for u in range(t,2*t) for r in range(q))
        base+=2*q*t
    x=tuple(left+right+list(range(2*H,N)))
    assert sorted(x)==list(range(N))
    return x,H


def literal_pass(x,g):
    """Independent ordinary complete insertion; successful shifts/C/scans."""
    if not isinstance(g,int) or g<1:raise ValueError('positive gap required')
    a=list(x);W=C=B=0
    for i in range(g,len(a)):
        v=a[i];j=i;B+=1
        while j>=g:
            C+=1
            if a[j-g]<v:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=v
    return tuple(a),W,C,B


def literal_word(x,word):
    W=C=B=0;rows=[];a=tuple(x)
    for g in word:
        a,w,c,b=literal_pass(a,g);W+=w;C+=c;B+=b
        rows.append(dict(g=g,W=w,C=c,B=b))
    return dict(output=a,W=W,C=C,B=B,rows=rows)


def rank_distance(x,y):
    """Adjacent NUMERIC label Cayley distance; O(N^2), exact."""
    if len(x)!=len(y) or sorted(x)!=list(range(len(x))) or sorted(y)!=sorted(x):
        raise ValueError('two rank permutations of the same size required')
    return sum((x[i]-x[j])*(y[i]-y[j])<0
               for i in range(len(x)) for j in range(i+1,len(x)))


def inversion_count(seq):
    def merge_count(a):
        if len(a)<2:return a,0
        mid=len(a)//2;L,c=merge_count(a[:mid]);R,d=merge_count(a[mid:])
        z=[];i=j=0;c+=d
        while i<len(L) and j<len(R):
            if L[i]<R[j]:z.append(L[i]);i+=1
            else:z.append(R[j]);j+=1;c+=len(L)-i
        return z+L[i:]+R[j:],c
    return merge_count(list(seq))[1]


def block_state(q,t,processed=False):
    n=q*t
    a=[2*t*(q-1-r)+u for u in range(2*t) for r in range(q)]
    if processed and q>=2:
        for u in range(t):
            for r in range(q//2):
                i=u*q+r;j=n+u*q+r+q//2
                assert a[i]>a[j]
                a[i],a[j]=a[j],a[i]
    return tuple(a)


def library_envelope(x,H,distance_weight=1,source_weight=1,stage=0):
    """Exact min-plus entry potential over ALL heterogeneous portfolios.

    All half-block partitions and all dyadic q dividing each block length
    are included. O(H^3 log(N+1)+N log(N+1)) ordinary arithmetic, O(H^2+N)
    memory; no enumeration of exponentially many portfolios/permutations.
    (1,1) certifies moves, (1,0) residual/extra comparisons, (2,1) TOTAL-2B.
    stage in [0,len(connector(H))] follows the SAME reference orbit and
    remaining reference fees; this makes a real Bellman supersolution.
    This computes a proof potential; its cost is NOT a Shellsort runtime.
    """
    x=tuple(x);N=len(x);alpha=distance_weight;beta=source_weight
    if sorted(x)!=list(range(N)) or not isinstance(H,int) or not 1<=2*H<=N:
        raise ValueError('rank permutation and 1<=2H<=N required')
    if any(not isinstance(a,int) or a<0 for a in (alpha,beta)):
        raise ValueError('nonnegative integer objective coefficients required')
    p=(H-1).bit_length()
    if not isinstance(stage,int) or not 0<=stage<=p:raise ValueError('invalid connector stage')
    # col[j][s] counts actual inversions from physical row-pairs i<s to j.
    col=[]
    for j in range(H):
        row=[0]
        for i in range(j):
            row.append(row[-1]+sum(x[a]>x[b] for a in (i,H+i) for b in (j,H+j)))
        col.append(row)
    cross=[[0]*(H+1) for _ in range(H+1)]
    for s in range(H):
        for t in range(s+1,H+1):cross[s][t]=cross[s][t-1]+col[t-1][s]
    dp=[None]*(H+1);back=[None]*(H+1);dp[0]=0;transitions=0
    for t in range(1,H+1):
        for s in range(t):
            n=t-s;q=1
            while n%q==0:
                rows=n//q
                processed=q>=2 and stage>p-(q.bit_length()-1)
                local=block_state(q,rows,processed)
                positions=[0]*(2*n)
                for i,r in enumerate(local):positions[r]=i
                order=[s+i if i<n else H+s+i-n for i in positions]
                inside=inversion_count([x[i] for i in order])
                fee=n//2 if q>=2 and not processed else 0
                candidate=dp[s]+alpha*(cross[s][t]+inside)+beta*fee
                if dp[t] is None or candidate<dp[t]:
                    dp[t]=candidate;back[t]=(s,q,rows)
                q*=2;transitions+=1
    blocks=[];t=H
    while t:
        s,q,rows=back[t];blocks.append((q,rows));t=s
    blocks=tuple(reversed(blocks));left=[];right=[];base=0;moves=0
    for q,rows in blocks:
        n=q*rows;processed=q>=2 and stage>p-(q.bit_length()-1)
        local=block_state(q,rows,processed)
        left.extend(base+a for a in local[:n]);right.extend(base+a for a in local[n:])
        moves+=n//2 if q>=2 and not processed else 0;base+=2*n
    y=tuple(left+right+list(range(2*H,N)))
    positions=[0]*N
    for i,r in enumerate(y):positions[r]=i
    D=inversion_count([x[i] for i in positions])
    tail=inversion_count(x)-inversion_count(x[:2*H])
    value=dp[H]+alpha*tail
    assert value==alpha*D+beta*moves
    return dict(status='EXACT_LIBRARY_ENVELOPE',value=value,blocks=blocks,
                reference=y,distance=D,reference_moves=moves,transitions=transitions,
                distance_weight=alpha,source_weight=beta,
                stage=stage,
                scope='proof-potential computation, not sorting time or a small worst bound')


def band_inversions(x,H):
    return sum(x[i]>x[i+g] for g in range(H,2*H)
               for i in range(max(0,len(x)-g)))


def source_certificate(blocks,N=None):
    blocks=tuple(blocks)
    y,H=reference(blocks,N);p=(H-1).bit_length();word=connector(H)
    mass=sum(q*t for q,t in blocks if q>=2)
    return dict(status='PROVED_REFERENCE_CLASS',input=y,H=H,word=word,
                moves=mass//2,comparisons=p*(len(y)-H)-((1<<p)-1),
                scans=p*(len(y)-H)-((1<<p)-1),
                scope='dyadic resonant portfolios, not arbitrary retained-order inputs')


def robust_certificate(x,blocks,prefix=(),suffix=()):
    """Reference-fixed prefix; suffix only macro gaps; one distance fee.

    Reject a prefix moving the reference. Never silently claim acquisition
    is free. The whole actual prefix, connector and suffix are all run.
    """
    blocks=tuple(blocks);y,H=reference(blocks,len(x));prefix=tuple(prefix);suffix=tuple(suffix)
    if any(not H<=g<2*H for g in suffix):raise ValueError('macro suffix required')
    py=literal_word(y,prefix)
    if py['W']:
        raise ValueError('prefix must fix reference, or its actual cost needs a separate certificate')
    word=prefix+connector(H)+suffix
    if any(not 1<=g<len(x) for g in word):raise ValueError('all full-word gaps must be legal')
    D=rank_distance(x,y);mass=sum(q*t for q,t in blocks if q>=2)
    scans=sum(len(x)-g for g in word)
    return dict(status='PROVED_ROBUST_REFERENCE_BOUND',word=word,distance=D,
                W_upper=mass//2+D,C_upper=scans+D,B=scans,
                TOTAL_upper=mass//2+2*D+2*scans,
                residual_band_upper=D,
                scope='same whole word and same original input; no distribution reset')
