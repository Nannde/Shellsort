"""Complete actual mirror-block face for odd action products, no writes.

Bounds are certificate-class necessities, not actual-input cost lower
bounds. The finite averaging stencil is a potential contrast, never
a sequence of independently chosen actual sorting stages.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def complete_mirror_face(H,sites,high_left,low_right,*,max_masks=100000):
    """Uniform independent subsets on one REAL complete binary block.

    All left sites outsideT LOW, all right sites outside reflection(T)
    HIGH. Selected left HIGH countP and right LOW countQ. Every cross
    edge of T x reflection(T) must be a legal macro edge.
    """
    T=tuple(sorted(set(sites)));p=len(T)
    if type(H) is not int or H<1 or p<2 or any(type(s) is not int or not 0<=s<H for s in T):
        raise ValueError('At least two distinct valid left sites required')
    if 2*max(T)>H-1:raise ValueError('Selected mirror block must be complete in actual macro geometry')
    if any(type(v) is not int or not 0<=v<=p for v in (high_left,low_right)):
        raise ValueError('Counts must lie in[0,p]')
    size=comb(p,high_left)*comb(p,low_right)
    if size>max_masks:return dict(status='UNKNOWN',reason='complete face averaging limit')
    N=2*H;leftlow=(1<<H)-1;faces=[]
    for U in combinations(T,high_left):
        for V in combinations(T,low_right):
            B=leftlow
            for s in U:B^=1<<s
            for s in V:B|=1<<(N-1-s)
            faces.append(B)
    assert len(faces)==size and len(set(faces))==size
    return dict(status='exact_algebraic_face',masks=faces,weight=F(1,size),
                blockSize=p,binaryAction= min(high_left,low_right),
                scope='Actual binary action is deterministically min(P,Q) for EVERY FULL macro color order; not a numerical-rank total cost or new INPUT law')


def complete_face_weight_budget(H,sites,pair_weights):
    """Exact six-point potential contrast and necessary paid-budget floor.

    p even>=2, T inouter mirror-compatible half. Quadratic averaged
    potential is annihilated; odd product contrast is-p*sum_Tv/2.
    A valid centered certificate makes c|B|+potential monotone from
    0 toL, so contrast magnitude<=4L.
    """
    v=tuple(map(F,pair_weights));T=tuple(sorted(set(sites)));p=len(T)
    if type(H) is not int or H<1 or len(v)!=H:
        raise ValueError('One pair weight for each ofH mirror pairs required')
    if p<2 or p%2 or any(type(s) is not int or not 0<=s<H for s in T) or 2*max(T)>H-1:
        raise ValueError('Even complete mirror block T required')
    weight=sum((v[s] for s in T),F(0))
    stencil=((0,p,1),(p//2,p,-2),(p,p,1),(0,0,-1),(p//2,0,2),(p,0,-1))
    contrast=-F(p,2)*weight;floor=F(p,8)*abs(weight)
    return dict(status='necessary_certificate_class_bound',sites=T,blockSize=p,
                signedBlockWeight=weight,stencil=stencil,oddProductContrast=contrast,
                totalBudgetLower=floor,positiveStencilMass=4,negativeStencilMass=4,
                premise='ALL-mask centered actual FULL-macro fee certificate with one fixed quadratic+odd-linear-times-actual-action potential, endpoint fully paid',
                scope='Method lower only; signed face averages are NOT compatible stages of one actual input')


def outer_half_weight_condition(H,pair_weights):
    """Uniform signed bound on the OUTER compatible half, H divisible8.

    A half-size subset has signed sum >=quarter of outer l1 mass.
    Complete-face contrast then forces outerL1<=128L/H.
    """
    if type(H) is not int or H<8 or H%8:raise ValueError('H positive multiple of8 required')
    v=tuple(map(F,pair_weights))
    if len(v)!=H:raise ValueError('H mirror-pair weights required')
    M=H//2;k=H//4;U=tuple(range(M));mass=sum((abs(v[s]) for s in U),F(0))
    ordered=sorted(U,key=lambda s:v[s]);bottom=tuple(ordered[:k]);top=tuple(ordered[-k:])
    T=max((bottom,top),key=lambda t:abs(sum((v[s] for s in t),F(0))))
    chosen=abs(sum((v[s] for s in T),F(0)));assert chosen>=mass/4
    cert=complete_face_weight_budget(H,T,v)
    assert cert['totalBudgetLower']>=F(H,128)*mass
    return dict(status='necessary_certificate_class_bound',outerHalfAbsoluteWeight=mass,
                selectedCompleteBlock=T,blockSignedWeight=cert['signedBlockWeight'],
                totalBudgetLower=F(H,128)*mass,
                premise=cert['premise'],scope=cert['scope'])


def complete_rectangle_face(H,left_sites,right_local_sites,high_left,low_right,*,max_masks=100000):
    """Uniform actual K_(P,Q) binary face in a physical complete rectangle.

    right_local_sites j represents physical H+j; U,V have equal p.
    This is broader than a mirror-paired block and requires maxU<=minV.
    """
    U=tuple(sorted(set(left_sites)));V=tuple(sorted(set(right_local_sites)));p=len(U)
    if type(H) is not int or H<1 or p<1 or len(V)!=p:
        raise ValueError('Equal nonempty physical left/right blocks required')
    if any(type(i) is not int or not 0<=i<H for i in U+V) or max(U)>min(V):
        raise ValueError('Every rectangular pair must be actually available')
    if any(type(v) is not int or not 0<=v<=p for v in (high_left,low_right)):
        raise ValueError('Counts must lie in[0,p]')
    size=comb(p,high_left)*comb(p,low_right)
    if size>max_masks:return dict(status='UNKNOWN',reason='rectangle averaging limit')
    masks=[]
    for X in combinations(U,high_left):
        for Y in combinations(V,low_right):
            B=(1<<H)-1
            for i in X:B^=1<<i
            for j in Y:B|=1<<(H+j)
            masks.append(B)
    return dict(status='exact_algebraic_face',masks=masks,weight=F(1,size),
                binaryAction=min(high_left,low_right),leftSites=U,rightLocalSites=V,
                scope='Real complete binary rectangle under EVERY FULL macro order; analytical input-face average only')


def inert_tail_face(H,q,tail_sites,high_left,low_right,tail_low,*,max_masks=100000):
    """Actual complete core plus TRUE binary-inert tail mirror pairs.

    CoreU=[2q,3q),coreV=[3q,4q); tail pairs s>=H-2q.
    tail_low=False puts BOTH endpoints HIGH, True BOTH LOW.
    Neither kind can have any binary inversion edge to the core or
    to another tail endpoint. Numeric refinements may still move.
    """
    if type(H) is not int or type(q) is not int or q<1 or H<8*q:
        raise ValueError('H>=8q,q>=1 required')
    D=tuple(sorted(set(tail_sites)))
    if not D or any(type(s) is not int or not H-2*q<=s<H for s in D):
        raise ValueError('Nonempty tail mirror subset required')
    base=complete_rectangle_face(H,range(2*q,3*q),range(3*q,4*q),high_left,low_right,max_masks=max_masks)
    if base['status']=='UNKNOWN':return base
    masks=[]
    for original in base['masks']:
        B=original
        for s in D:
            if tail_low:B|=(1<<s)|(1<<(2*H-1-s))
            else:B&=~((1<<s)|(1<<(2*H-1-s)))
        masks.append(B)
    base.update(masks=masks,tailSites=D,tailLow=bool(tail_low),
                scope='TRUE binary-inert tail roles; all numeric/background gates still belong to actual FULL word, not declared free')
    return base


def signed_fixed_size_subset(weights,k):
    """Find k-set with abs(sum)>=k/(2M) l1 for1<=k<=M/2."""
    v=tuple(map(F,weights));M=len(v)
    if type(k) is not int or k<1 or 2*k>M:raise ValueError('1<=k<=M/2 required')
    order=sorted(range(M),key=lambda i:v[i]);candidates=(tuple(order[:k]),tuple(order[-k:]))
    chosen=max(candidates,key=lambda T:abs(sum((v[i] for i in T),F(0))))
    mass=sum(map(abs,v),F(0));value=abs(sum((v[i] for i in chosen),F(0)))
    assert value>=F(k,2*M)*mass
    return dict(indices=chosen,signedWeight=sum((v[i] for i in chosen),F(0)),absoluteMass=mass,
                fractionFloor=F(k,2*M))


def global_linear_action_class_floor(H,m):
    """ALL weights, even unbounded: exact necessary price floor.

    With q=floor(H/8), actual rectangle and inert-tail face contrasts
    force S<=4(H-q)L/q^2. Combining447 forces L>=B/D. No supplied
    potential or actual move maximum is computed by this arithmetic.
    """
    if any(type(a) is not int for a in (H,m)) or H<8 or m<1 or H<m*m+1:
        raise ValueError('H>=8,m>=1,H>=m^2+1 required')
    q=H//8;p=2*q;M=H-p
    norm_factor=F(4*(H-q),q*q)
    D=1+4*H*norm_factor
    harmonic=sum((F(1,j) for j in range(1,m+1)),F(0))
    B=F(H-m*m,2)*harmonic
    assert D<=3361
    return dict(status='necessary_certificate_class_bound',q=q,rectangleSize=p,prefixLength=M,
                prefixAbsoluteWeightPerBudget=F(16*M,p*p),tailAbsoluteWeightPerBudget=F(4,q),
                totalAbsoluteWeightPerBudget=norm_factor,relaxationFactor=D,
                harmonicBase=B,totalBudgetLower=B/D,
                premise='ALL-mask actual FULL-macro centered-fee certificate Q2+ell_v*A_H, arbitrary signed fixed quadratic/weights, endpoints fully paid',
                scope='Rules out ALL growing coefficient choices in this certificate class; no actual Shellsort asymptotic lower')
