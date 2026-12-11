"""Paid circular block composition and independent finite checks of BC1--5."""
from fractions import Fraction as F
import json
from scratch_root_oct26_rational_staircase import Profile
from scratch_root_oct26_circular_code_certificate import build,check


def acquire(state,x,rows):
    h=min(state.value(2*x)/2,state.value(3*x)/3)
    if h<=state.value(x):
        return state
    nxt=state.acquire(x,h)
    c,z=nxt.stats()
    rows.append(dict(x=str(x),h=str(h),gap_scale=str(x-h),
                     conductor_scale=str(c),genus_scale=str(z)))
    return nxt


def anchor(m,epsilon):
    """At most (m-1)*ceil(log2(1/epsilon)) genuine actions."""
    state=Profile()
    rows=[]
    sweeps=0
    while F(1,m)-state.value(F(1,m))>epsilon:
        before=max(F(j,m)-state.value(F(j,m)) for j in range(m))
        for j in range(1,m):
            state=acquire(state,F(j,m),rows)
        after=max(F(j,m)-state.value(F(j,m)) for j in range(m))
        assert after<=before/2
        sweeps+=1
    return state,rows,sweeps


def compose(code,m,epsilon):
    check(code)
    xs=list(map(F,code['points']))
    costs=list(map(F,code['costs']))
    C=F(code['C'])
    zeta=[]
    reciprocal=F(0)
    for i,(x,alpha) in enumerate(zip(xs,costs)):
        values=[]
        for k,indices in zip((2,3),code['parents'][i]):
            position=sum((xs[j] for j in indices),F(0))
            rho=(k*x-position)%1
            ell=position+rho-k*x
            assert ell.denominator==1
            nu=(-int(ell))%m
            values.append((nu+sum((zeta[j] for j in indices),F(0)))/k)
        zeta.append(max(values))
        reciprocal+=1/alpha
        assert zeta[-1]<=(m-1)*alpha*reciprocal/2
    L=m-1+max(sum((zeta[j] for j in subset),F(0)) for subset in code['cover'])
    assert L<=(m-1)*(1+C*reciprocal/2)
    state,rows,sweeps=anchor(m,epsilon)
    prefix_count=len(rows)
    actual_epsilon=F(1,m)-state.value(F(1,m))
    for x,alpha,z in zip(xs,costs,zeta):
        y=x/m
        parent=max((2*y-state.value(2*y))/2,(3*y-state.value(3*y))/3)
        gamma=alpha/m+actual_epsilon*z
        assert parent<=gamma
        state=acquire(state,y,rows)
    actual_C,_=state.stats()
    bound=C/m+actual_epsilon*L
    assert actual_C<=bound
    output=build(rows)
    check(output)
    return dict(m=m,requested_epsilon=str(epsilon),epsilon=str(actual_epsilon),
                prefix_passes=prefix_count,appended_passes=len(rows)-prefix_count,
                sweeps=sweeps,L=str(L),universal_L=str((m-1)*(1+C*reciprocal/2)),
                C=str(actual_C),bound=str(bound),rows=rows)


def anchor_short_orbit(m,epsilon):
    """DO1--2, Mersenne m, paid short doubling-orbit sweeps."""
    assert m>=3 and (m+1)&m==0
    a=(m+1).bit_length()-1
    points=[F(2**j,m) for j in range(a)]
    state=Profile()
    rows=[]
    sweeps=0
    while F(1,m)-state.value(F(1,m))>epsilon:
        before=max(x-state.value(x) for x in points)
        for x in points:
            state=acquire(state,x,rows)
        after=max(x-state.value(x) for x in points)
        assert after<=2*before/3
        sweeps+=1
    return state,rows,sweeps


def compose_slack(code,m,short_orbit=False):
    """BC6--7 with eta=1/H, including actual paid anchor acquisition."""
    check(code)
    xs=list(map(F,code['points']))
    costs=list(map(F,code['costs']))
    C=F(code['C'])
    depth=[]
    for pair in code['parents']:
        depth.append(1+max([depth[j] for subset in pair for j in subset]+[0]))
    H=max(depth)
    eta=F(1,H)
    epsilon=min(2*eta*min(costs)/(m*(m-1)),C/(2*m*(m-1)))
    state,rows,sweeps=(anchor_short_orbit if short_orbit else anchor)(m,epsilon)
    prefix_count=len(rows)
    actual_epsilon=F(1,m)-state.value(F(1,m))
    for x,alpha,h in zip(xs,costs,depth):
        y=x/m
        parent=max((2*y-state.value(2*y))/2,(3*y-state.value(3*y))/3)
        gamma=(1+eta)**h*alpha/m
        assert parent<=gamma
        state=acquire(state,y,rows)
    actual_C,_=state.stats()
    bound=(1+eta)**H*C/m+(m-1)*actual_epsilon
    assert actual_C<=bound
    assert (1+eta)**H<=3
    if m>=6:
        assert bound<=7*C/(2*m)
    output=build(rows)
    check(output)
    return dict(m=m,parent_depth=H,epsilon=str(actual_epsilon),short_orbit=short_orbit,
                prefix_passes=prefix_count,appended_passes=len(rows)-prefix_count,
                C=str(actual_C),bound=str(bound),source_C=str(C),
                independent_certificate=check(output))


def main():
    data=json.load(open('scratch-root-oct26-rational-budgeted-30-lab.json',encoding='utf-8'))
    results=[]
    for size in (3,6,12,30):
        code=build(data['history'][:size])
        for m in (2,3,4,5,8):
            result=compose(code,m,F(1,64))
            result.pop('rows')
            result['source_actions']=size
            results.append(result)
    print(json.dumps(dict(cases=len(results),results=results,
                         scope='exact paid compositions; no asymptotic saving claimed')))


if __name__=='__main__':
    main()
