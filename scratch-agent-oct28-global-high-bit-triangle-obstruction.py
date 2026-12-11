"""Exact endpoint-zero triangle audit, with true old physical prices."""
from fractions import Fraction
from itertools import product
import json


def triangle_table(B,H):
    radices=[]
    left=H
    while left>1:
        radix=min(B,left)
        radices.append(radix)
        left//=radix
    T=[]
    for u in range(H):
        value=0
        for radix in radices:
            digit=u%radix
            u//=radix
            value+=min(digit,radix-1-digit)
        T.append(value)
    return T,radices


def case(B,H,R,rho,M,c):
    T,radices=triangle_table(B,H)
    K=1
    while (rho+1)**K<B:
        K+=1
    numerator=H*R**(K-1)
    denominator=K*B
    lam=rho-B
    bound_checks=held_checks=current_checks=0
    d=1
    while d<H:
        for i in range(H):
            assert abs(T[(i+d)%H]-T[i])<=1
            current_checks+=1
        current_g=H+c*d%H
        assert current_g*denominator>numerator
        for k in range(1,13):
            shift=pow(lam,k,H)*d%H
            limit=min((rho+1)**k,k*B)
            oldH=R**k*H
            oldc=c*pow(lam,k,oldH)%oldH
            oldg=oldH+oldc*d%oldH
            for i in range(H):
                change=T[(i+shift)%H]-T[i]
                assert abs(change)<=limit
                assert oldg*denominator+numerator*change>0
                bound_checks+=1
                held_checks+=1
        d*=B
    p=radices.count(B)
    assert B>=4*M
    # Same full low-bit cell, exact high-subdigit oscillation.
    phase=0
    place=1
    for radix in radices:
        if radix==B:
            phase+=(B//2-M)*place
        place*=radix
    assert T[phase]-T[0]>=p*B//4
    variance_checks=0
    if B>=8*M:
        for low in range(M):
            values=[min(u,B-1-u) for u in range(low,B,M)]
            mean=Fraction(sum(values),len(values))
            variance=sum((x-mean)**2 for x in values)/len(values)
            assert variance>=Fraction(B*B,2048)
            variance_checks+=1
    return dict(B=B,H=H,R=R,rho=rho,M=M,c=c,K=K,
                delta=str(Fraction(numerator,denominator)),
                full_digits=p,max_height=str(Fraction(numerator*max(T),denominator)),
                exact_uniform_obstruction=str(Fraction(numerator*p*B,8*denominator)),
                shift_bound_checks=bound_checks,true_old_held_checks=held_checks,
                current_inert_checks=current_checks,
                conditional_variance_checks=variance_checks)


def production_scales():
    rows=[]
    for t in [256,1024,4096,16384,65536]:
        logR=max(8,t//t.bit_length())
        r=max(logR+3,int((t*logR)**0.5))
        R=1<<logR
        M=R//64
        K=(t+r-1)//r
        # Exact factor in HT5 relative to H*p*M; report bit length
        # instead of printing huge powers or floating estimates.
        ratio=Fraction(R**(K-1),8*K*M)
        rows.append(dict(t=t,log2R=logR,r=r,K=K,
                         ratio_numerator_bits=ratio.numerator.bit_length(),
                         ratio_denominator_bits=ratio.denominator.bit_length(),
                         ratio_greater_than_one=ratio>1))
    return rows


def kendall_obstruction_case(B,m,R,rho,M,c):
    H=B**m
    K=1
    while (rho+1)**K<B:
        K+=1
    delta=Fraction(H*R**(K-1),K*B)
    assert delta*m*B/4>H
    choices=[(u,v) for u in range(B//2,5*B//8)
             for v in range(7*B//8,B) if u%M==v%M]
    coordinates=[]
    for digitpairs in product(choices,repeat=m):
        u=sum(pair[0]*B**j for j,pair in enumerate(digitpairs))
        v=sum(pair[1]*B**j for j,pair in enumerate(digitpairs))
        heightdrop=delta*sum(vv-uu for uu,vv in digitpairs)
        assert heightdrop>H
        coordinates.append((u,v,heightdrop))
    expected=Fraction(H)*Fraction(B,64*M)**m
    assert expected.denominator==1 and len(coordinates)==expected
    q=B//M
    counts=[0]*q
    discordance_checks=0
    def lowcell(u):
        return tuple(u//(B**j)%B%M for j in range(m))
    for aidx in range(q):
        a=aidx*M*B**(m-1)
        for u,v,drop in coordinates:
            for uu,vv in [(u,v),(H-1-u,H-1-v)]:
                up=(uu+a)%H
                vp=(vv+a)%H
                assert lowcell(up)==lowcell(vp)
                iu=c*up%H
                iv=c*vp%H
                if iu<iv:
                    assert drop>iv-iu
                    counts[aidx]+=1
                    discordance_checks+=1
    assert Fraction(sum(counts),q)>=(1-Fraction(2*M,B))*len(coordinates)
    best=max(counts)
    assert best>=Fraction(3,4)*len(coordinates)
    return dict(B=B,m=m,H=H,R=R,rho=rho,M=M,c=c,K=K,
                pairs=len(coordinates),allowed_phases=q,
                exact_average=str(Fraction(sum(counts),q)),
                maximum_actual_discordances=best,
                strict_raw_discordance_checks=discordance_checks,
                encoded_phase=counts.index(best)*M*B**(m-1),
                actual_phase=c*counts.index(best)*M*B**(m-1)%H)


def literal_kendall_crosscheck(geometry):
    B,m,H,R,rho,M,c=(geometry[k] for k in ('B','m','H','R','rho','M','c'))
    N=64*H
    T,_=triangle_table(B,H)
    K=geometry['K']
    delta=Fraction(H*R**(K-1),K*B)
    assert delta.denominator==1
    delta=int(delta)
    a=geometry['encoded_phase']
    inv=pow(c,-1,H)
    profile=[delta*T[(inv*i-a)%H] for i in range(H)]
    def cell(i):
        u=inv*i%H
        return tuple(u//B**j%B%M for j in range(m))
    def modelheight(i):
        return H*sum((-3 if j%2 else 5)*(z+1) for j,z in enumerate(cell(i)))
    X=[i+profile[i%H] for i in range(N)]
    Y=[i+modelheight(i) for i in range(N)]
    def ranks(raw):
        order=sorted(range(N),key=lambda i:(raw[i],i))
        out=[0]*N
        for rank,i in enumerate(order):
            out[i]=rank
        return out
    rx,ry=ranks(X),ranks(Y)
    relative=[0]*N
    for x,y in zip(rx,ry):
        relative[x]=y
    tree=[0]*(N+1)
    inversion_distance=0
    for seen,value in enumerate(relative):
        upto=0
        idx=value+1
        while idx:
            upto+=tree[idx]
            idx-=idx&-idx
        inversion_distance+=seen-upto
        idx=value+1
        while idx<=N:
            tree[idx]+=1
            idx+=idx&-idx
    selected_lower=N//H*geometry['maximum_actual_discordances']
    assert inversion_distance>=selected_lower
    # Actually execute the once-ranked X's ENTIRE prefix and current row.
    depth=0
    while R**depth*H<N:
        depth+=1
    data=list(rx)
    comparisons=scans=passes=moves=0
    for k in range(depth,-1,-1):
        oldH=R**k*H
        oldc=c*pow(rho-B,k,oldH)%oldH
        ds=[]
        d=1
        while d<oldH:
            ds.append(d)
            d*=B
        gaps=[oldH]+[oldH+oldc*d%oldH for d in reversed(ds)]
        for g in gaps:
            passes+=1
            for i in range(g,N):
                scans+=1
                key=data[i]
                j=i
                while j>=g:
                    comparisons+=1
                    if data[j-g]<key:
                        break
                    data[j]=data[j-g]
                    j-=g
                    moves+=1
                data[j]=key
    assert data==rx and moves==0
    return dict(N=N,B=B,H=H,c=c,encoded_phase=a,
                actual_numeric_kendall=inversion_distance,
                selected_discordance_lower=selected_lower,
                actual_prefix_and_current_passes=passes,
                successful_shifts=moves,comparisons=comparisons,scans=scans)


if __name__=='__main__':
    params=[(8,4096,2,7,2,1),(16,4096,2,7,2,3),
            (32,32768,2,7,4,17),(16,1024,2,7,2,67),
            (64,4096,8,31,8,137)]
    cases=[case(*p) for p in params]
    kendall=[kendall_obstruction_case(*p) for p in
             [(64,2,8,31,2,1),(64,2,8,31,2,137),
              (64,3,8,31,4,515),(16,5,2,7,2,531441)]]
    literal=literal_kendall_crosscheck(kendall[1])
    output={'cases':cases,'production_scale_checks':production_scales(),
            'actual_kendall_obstruction_cases':kendall,
            'literal_once_ranked_kendall':literal,'failures':0}
    with open('scratch-agent-oct28-global-high-bit-triangle-obstruction-audit.json','w') as f:
        json.dump(output,f,indent=2)
    print(json.dumps(output,indent=2))
