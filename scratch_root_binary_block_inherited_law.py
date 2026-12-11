"""Exact inherited law of a physical block of a uniform 2-sorted input.

All probabilities are integer fibers over one original rank-allocation space.
No random-WORD interpretation or uniform local-image reset.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from scratch_root_temporal_block_transport import profile


def params(N,start,n):
    if N<1 or start<0 or n<1 or start+n>N:
        raise ValueError('nonempty physical block within positive N required')
    ell=((N+1)//2,N//2)
    a=((start+1)//2,start//2)
    end=start+n
    b=((end+1)//2,end//2)
    m=tuple(v-u for u,v in zip(a,b))
    return ell,a,m


def words(counts):
    n=sum(counts)
    for where in combinations(range(n),counts[0]):
        z=[1]*n
        for i in where:z[i]=0
        yield tuple(z)


def run_length(z,reverse=False):
    seq=z[::-1] if reverse else z
    return next((i for i,v in enumerate(seq) if v!=seq[0]),len(seq))


def fiber(z,ell,a,m):
    """Number of global words projecting to z after count-window selection."""
    z=tuple(z);ell=tuple(ell);a=tuple(a);m=tuple(m)
    if any(a[c]<0 or m[c]<0 or a[c]+m[c]>ell[c] for c in [0,1]):
        raise ValueError('invalid chain windows')
    if not z or any(z.count(c)!=m[c] for c in [0,1]):
        raise ValueError('local color word count mismatch')
    N=sum(ell);den=comb(N,ell[0])
    if min(m)==0:return den
    first=z[0];last=z[-1]
    r=run_length(z);s=run_length(z,True)
    tails=tuple(ell[c]-a[c]-m[c] for c in [0,1])
    if r==m[first]:
        assert r+s==len(z) and first!=last
        threshold=a[first]+m[first]
        tail=tails[first]
        return sum(comb(threshold+b-1,b)*comb(N-threshold-b,tail)
                   for b in range(a[1-first]+1))
    return comb(sum(a)+r,a[1-first])*comb(sum(tails)+s,tails[1-last])


def input_from_colors(z,start):
    """Global chain colors become local physical parity, accounting for phase."""
    out=[None]*len(z);used=[0,0];phase=start%2
    for rank,c in enumerate(z):
        parity=(c-phase)%2
        site=parity+2*used[c]
        if site>=len(z):raise ValueError('not a contiguous physical-block count pattern')
        out[site]=rank;used[c]+=1
    assert all(v is not None for v in out)
    return tuple(out)


def entrance_law(N,start,n,max_color_words=100000):
    ell,a,m=params(N,start,n)
    count=comb(n,m[0])
    if count>max_color_words:
        return dict(status='UNKNOWN',reason='local color-word cap',values=None)
    den=comb(N,ell[0]);entries=[]
    for z in words(m):
        weight=fiber(z,ell,a,m)
        entries.append(dict(colors=z,fiber=weight,input=input_from_colors(z,start)))
    assert sum(e['fiber'] for e in entries)==den
    return dict(status='EXACT',denominator=den,entries=entries,
                ell=ell,old_prefix=a,selected_counts=m,
                scope='true physical projection of uniform Fix(2)')


def enumerated_occupation_coefficients(N,start,n,max_color_words=100000):
    law=entrance_law(N,start,n,max_color_words)
    if law['status']!='EXACT':return law
    nums=[0]*(n//2+1)
    for entry in law['entries']:
        h=0
        for c in entry['colors']:
            up=(c==start%2)
            if up and h:
                nums[abs(h)]+=entry['fiber']
            h+=1 if up else -1
        assert h==n%2
    return dict(status='EXACT',denominator=law['denominator'],numerators=nums,
                coefficients=[Fraction(v,law['denominator']) for v in nums])


def occupation_coefficients(N,start,n,max_terms=2000000):
    """Polynomial exact bridge count, not enumeration of local color words.

    Mark the next selected local-even key on the GLOBAL rank-count bridge.
    The two clipped global counts determine the actual local height.
    """
    ell,a,m=params(N,start,n)
    even=start%2;other=1-even
    terms=m[even]*(ell[other]+1)
    if terms>max_terms:
        return dict(status='UNKNOWN',reason='marked bridge work cap',values=None)
    nums=[0]*(n//2+1);den=comb(N,ell[0])
    for u in range(a[even],a[even]+m[even]):
        selected_even=u-a[even]
        for v in range(ell[other]+1):
            selected_other=min(m[other],max(0,v-a[other]))
            h=selected_even-selected_other
            if h==0:continue
            ways=comb(u+v,u)*comb(N-u-v-1,ell[even]-u-1)
            nums[abs(h)]+=ways
    return dict(status='EXACT',denominator=den,numerators=nums,terms=terms,
                coefficients=[Fraction(v,den) for v in nums],
                scope='exact clipped global rank-count bridge')


def edge_actions(radius,word):
    if any(not isinstance(q,int) or q<=0 for q in word):raise ValueError('positive gaps required')
    A=[]
    for e in range(radius+1):
        cur=e;fee=0
        for q in word:
            if q%2==0:continue
            d=(cur+(q-1)//2)//q
            fee+=abs(d);cur=(-1 if d%2 else 1)*(cur-q*d)
        A.append(fee)
    return A


def expected_moves(N,start,n,word,max_terms=2000000):
    coeff=occupation_coefficients(N,start,n,max_terms)
    if coeff['status']!='EXACT':return coeff
    A=edge_actions(n//2,word)
    value=sum((c*a for c,a in zip(coeff['coefficients'],A)),Fraction(0))
    return dict(status='EXACT',value=value,occupation=coeff,
                scope='one fixed word on true inherited block law')


def enumerated_expected_profile(N,start,n,word,max_color_words=100000):
    law=entrance_law(N,start,n,max_color_words)
    if law['status']!='EXACT':return law
    totals={k:[0]*len(word) for k in ['W','C','E']}
    for entry in law['entries']:
        pr=profile(entry['input'],word)
        for key in totals:
            for j,val in enumerate(pr[key]):totals[key][j]+=val*entry['fiber']
    return dict(status='EXACT',**{k:[Fraction(v,law['denominator']) for v in nums]
                                for k,nums in totals.items()})


def expected_profile(N,start,n,word,max_terms=4000000):
    """Exact W/C/jointE means from marked GLOBAL rank-count bridges.

    O(N*n*len(word)) integer arithmetic; no local-word enumeration and no
    uniform resetting at any intermediate pass. Actual nonroot MIN records
    and token endpoint positions are both calculated from linked thresholds.
    """
    word=tuple(word)
    if any(not isinstance(g,int) or g<=0 for g in word):raise ValueError('positive gaps required')
    ell,a,m=params(N,start,n);phase=start%2
    terms=sum(m[c]*(ell[1-c]+1) for c in [0,1])*max(1,len(word))
    if terms>max_terms:
        return dict(status='UNKNOWN',reason='marked profile work cap',values=None)
    heights=[{h:h for h in range(-n,n+2)}]
    for g in word:
        old=heights[-1]
        if g%2==0:heights.append(dict(old));continue
        r=(g-1)//2
        def fold(h):
            z=(h+r)%(2*g)
            return -r+min(z,2*g-z)
        heights.append({h:fold(v) for h,v in old.items()})
    def pos(t,tau,h,step):
        before=heights[t][h];delta=heights[t][h+step]-before
        assert abs(delta)==1
        return tau+before if delta==1 else tau-before+1
    den=comb(N,ell[0]);W=[0]*len(word);R=[0]*len(word);E=[0]*len(word)
    for c in [0,1]:
        other=1-c
        for u in range(a[c],a[c]+m[c]):
            for v in range(ell[other]+1):
                selected=[0,0]
                selected[c]=u-a[c]
                selected[other]=min(m[other],max(0,v-a[other]))
                tau=sum(selected);h=selected[phase]-selected[1-phase]
                step=1 if c==phase else -1
                ways=comb(u+v,u)*comb(N-u-v-1,ell[c]-u-1)
                for t,g in enumerate(word):
                    H=heights[t][h]
                    delta=heights[t][h+step]-H
                    p=pos(t,tau,h,step);pnew=pos(t+1,tau,h,step)
                    assert 0<=p<n and 0<=pnew<n and (pnew-p)%g==0
                    E[t]+=abs(pnew-p)//g*ways
                    if g%2:
                        r=(g-1)//2
                        numerator=-H-r if delta==1 else H-r-1
                        W[t]+=max(0,-((-numerator)//g))*ways
                    if g<=p<2*g:
                        predecessor=p-g
                        count_even=(tau+H)//2;count_odd=(tau-H)//2
                        low=predecessor//2 < (count_even if predecessor%2==0 else count_odd)
                        if not low:R[t]+=ways
    C=[W[t]+max(0,n-g)*den-R[t] for t,g in enumerate(word)]
    return dict(status='EXACT',W=[Fraction(v,den) for v in W],
                C=[Fraction(v,den) for v in C],E=[Fraction(v,den) for v in E],
                R_nonroot=[Fraction(v,den) for v in R],terms=terms,
                scope='one true inherited law; linked whole-word thresholds')
