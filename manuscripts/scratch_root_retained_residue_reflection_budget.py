"""Joint sorted-residue reflection budget on actual q-sorted macro inputs.

No writes. Uniform GLOBAL full color word, not uniform original INPUT.
Retained q acquisition is separate. All actual external numeric updates
and scans retained. Classical sorted-half reflection formulas reused.
"""
from fractions import Fraction as F
from math import comb


def reflection_edge_fee(h):
    if type(h) is not int:raise ValueError('Integer path height required')
    if h<0:return F(0)
    if h==0:return F(1)
    k=(h+1)//2
    return 2-F(comb(2*k,k),4**k)


def sorted_half_reflection_energy(left,right,*,max_entries=4096):
    L=tuple(left);R=tuple(right)
    if len(L)!=len(R) or len(set(L+R))!=len(L+R):raise ValueError('Equal-width distinct numeric halves required')
    if any(a>=b for row in (L,R) for a,b in zip(row,row[1:])):raise ValueError('Both numeric side lists must be strictly increasing')
    if type(max_entries) is not int or max_entries<0:raise ValueError('Nonnegative entry limit required')
    if len(L+R)>max_entries:return dict(status='UNKNOWN',reason='explicit merge-path entry limit')
    word=tuple(side for v,side in sorted([(v,-1) for v in L]+[(v,1) for v in R]))
    h=0;value=F(0)
    for step in word:
        value+=reflection_edge_fee(min(h,h+step))/2;h+=step
    assert h==0
    return dict(status='exact_sorted_half_edge_energy',energy=value,rankSideWord=word,
                scope='Sorted side lists; uniform own-diagonal future mean, monotone under sorted coordinatewise L-down/R-up updates')


def halfrotation_reflection_mean(m):
    if type(m) is not int or m<0:raise ValueError('Nonnegative width required')
    k=m//2;c=F(comb(2*k,k),4**k)
    return (4*k+1)*(1-c) if m%2==0 else 4*k+3-(4*k+2)*c


def _validate(x,q,max_sites,max_blocks):
    if not x or len(x)%2 or any(type(v) is not int for v in x) or len(set(x))!=len(x):
        raise ValueError('Even ordinary distinct integer numeric array required')
    H=len(x)//2
    if type(q) is not int or not 1<=q<=H:raise ValueError('Retained q must satisfy1<=q<=H')
    if any(type(v) is not int or v<0 for v in (max_sites,max_blocks)):raise ValueError('Nonnegative finite resource limits required')
    if len(x)>max_sites or q*q>max_blocks:return dict(status='UNKNOWN',reason='explicit site/residue-block limit')
    if any(x[i]>=x[i+q] for i in range(len(x)-q)):
        return dict(status='NOT_APPLICABLE',reason='Actual full input does not hold q-order')
    return None


def retained_residue_reflection_energy(values,q,*,max_sites=2048,max_blocks=4096):
    x=tuple(values);problem=_validate(x,q,max_sites,max_blocks)
    if problem is not None:return problem
    H=len(x)//2;blocks=[];Phi=F(0);envelope=F(0)
    for a in range(q):
        U=tuple(range(a,H,q))
        for b in range(q):
            V=tuple(range(H+b,2*H,q));eps=int(a>b)
            s=min(len(U),len(V)-eps)
            if s<=0:continue
            left=U[:s];right=V[eps:eps+s]
            colors=tuple(b-a+q*(eps+c) for c in range(s))
            assert all(0<=c<H for c in colors)
            value=sorted_half_reflection_energy(tuple(x[i] for i in left),tuple(x[j] for j in right),max_entries=max_sites)['energy']
            same_physical=(a-(H+b))%q==0
            if same_physical:assert value==0
            else:envelope+=halfrotation_reflection_mean(s)
            blocks.append(dict(leftResidue=a,rightOffsetResidue=b,width=s,leftSites=left,rightSites=right,
                               ownColors=colors,energy=value,samePhysicalResidue=same_physical))
            Phi+=value
    assert 0<=Phi<=envelope<=2*H*(q-1)
    return dict(status='proved_joint_residue_potential',energy=Phi,blocks=tuple(blocks),
                uniformMeanMovesUpper=Phi,universalEntryEnvelope=envelope,coarseUpper=2*H*(q-1),
                keyComparisonsEveryFullWord=H*(H+1)//2,
                scope='Actual q-sorted entrance; entire uniform GLOBAL macro color permutation, all external updates retained. W+Phi+actual external dissipation is martingale; acquisition/scans separate')


def actual_uniform_color_budget(values,q,remaining_offsets=None,*,max_sites=128,max_blocks=256):
    x=tuple(values);problem=_validate(x,q,max_sites,max_blocks)
    if problem is not None:return problem
    H=len(x)//2
    remaining=tuple(range(H)) if remaining_offsets is None else tuple(remaining_offsets)
    if len(set(remaining))!=len(remaining) or any(type(c) is not int or not 0<=c<H for c in remaining):
        raise ValueError('Distinct true remaining macro offsets required')
    omitted=set(range(H))-set(remaining)
    if any(x[i]>x[H+i+c] for c in omitted for i in range(H-c)):
        return dict(status='NOT_APPLICABLE',reason='Omitted color is active; cannot be a processed/inert prefix color')
    entry=retained_residue_reflection_energy(x,q,max_sites=max_sites,max_blocks=max_blocks)
    rows=[]
    for c in remaining:
        a=list(x);fee=0
        for i in range(H-c):
            j=H+i+c
            if a[i]>a[j]:a[i],a[j]=a[j],a[i];fee+=1
        nxt=retained_residue_reflection_energy(a,q,max_sites=max_sites,max_blocks=max_blocks)
        assert nxt['status']=='proved_joint_residue_potential'
        D=F(0)
        for old,new in zip(entry['blocks'],nxt['blocks']):
            if c not in old['ownColors']:
                loss=old['energy']-new['energy'];assert loss>=0;D+=loss
        increment=fee+nxt['energy']-entry['energy']+D
        rows.append(dict(color=c,actualMoves=fee,energyAfter=nxt['energy'],externalDissipation=D,
                         martingaleIncrement=increment))
    assert sum((r['martingaleIncrement'] for r in rows),F(0))==0
    den=max(1,len(rows))
    return dict(status='exact_conditional_global_color_budget',energy=entry['energy'],events=tuple(rows),
                expectedNextMoves=F(sum(r['actualMoves'] for r in rows),den),
                expectedExternalDissipation=sum((r['externalDissipation'] for r in rows),F(0))/den,
                conditionalMartingaleIncrement=F(0),
                scope='ONE actual retained state, uniform TRUE remaining color list; no independent residue sampling or fresh image law')


def exact_two_sorted_macro_mean(values,*,max_sites=2048):
    x=tuple(values)
    if not x or len(x)%2 or len(set(x))!=len(x):raise ValueError('Even distinct numeric array required')
    if type(max_sites) is not int or max_sites<0:raise ValueError('Nonnegative site limit required')
    H=len(x)//2
    if len(x)>max_sites:return dict(status='UNKNOWN',reason='explicit two-chain input limit')
    if any(x[i]>=x[i+2] for i in range(len(x)-2)):
        return dict(status='NOT_APPLICABLE',reason='Input is not genuinely2-sorted')
    if H==1:mean=F(int(x[0]>x[1]));blocks=()
    else:
        entry=retained_residue_reflection_energy(x,2,max_sites=max_sites)
        blocks=tuple(row for row in entry['blocks'] if row['energy']>0)
        assert len(blocks)<=1
        mean=entry['energy']
    width=(H+1)//2;maximum=halfrotation_reflection_mean(width)
    assert mean<=maximum
    return dict(status='exact_ALL_2sorted_input_mean',actualExpectedMoves=mean,
                maximumOverAll2SortedInputs=maximum,maximumActiveAtomWidth=width,
                activeBlocks=blocks,combinedStaticPlusInnovationEnergy=2*mean,
                keyComparisonsEveryFullWord=H*(H+1)//2,
                scope='ALL 2-sorted entrances, ANY H; exact mean under uniform GLOBAL full macro WORD. Not uniform INPUT or free2-sort acquisition')


def two_sorted_halfrotation_source(H,*,max_sites=2048):
    if type(H) is not int or H<1:raise ValueError('Positive integer H required')
    if type(max_sites) is not int or max_sites<0:raise ValueError('Nonnegative site limit required')
    if 2*H>max_sites:return dict(status='UNKNOWN',reason='explicit ordinary source length limit')
    K=(H+1)//2;b=1-H%2;x=[None]*(2*H)
    for u in range(K):x[2*u]=H+u;x[H+2*u+b]=H-K+u
    low=iter(range(H-K));high=iter(range(H+K,2*H))
    for i in range(H):
        if x[i] is None:x[i]=next(low)
    for i in range(H,2*H):
        if x[i] is None:x[i]=next(high)
    assert sorted(x)==list(range(2*H)) and all(x[i]<x[i+2] for i in range(2*H-2))
    return dict(status='exact_ordinary_2sorted_extremizer',values=tuple(x),atomWidth=K,
                activeOffsets=tuple(b+2*d for d in range(K)),
                uniformMeanMoves=halfrotation_reflection_mean(K),
                maximumWordMoves=K*(K+1)//2,
                scope='Attains ALL-input2-sorted uniform WORD maximum; descending atom order attains deterministic quadratic word cost')
