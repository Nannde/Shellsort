"""All-arity moves-only ancestry with geometric first-active gaps.

Periodic state u_a is inverse displacement: key a has position a+u_a,
extended by p_(a+k)=p_a+k. All states have zero charge and |u|<=D.
No finite source is reselected between passes; scans play no role.
"""
from itertools import product
from math import prod
from collections import Counter,defaultdict
from functools import lru_cache


def validate(u):
    k=len(u)
    if k<2 or sum(u)!=0 or len({(a+v)%k for a,v in enumerate(u)})!=k:
        raise ValueError("zero-charge periodic inverse bijection required")


def to_array(u):
    validate(u);k=len(u);v=[None]*k
    for a,z in enumerate(u):
        pos=a+z;r=pos%k
        v[r]=a-pos
    assert sum(v)==0
    return tuple(v)


def to_inverse(v):
    k=len(v);u=[None]*k
    for r,z in enumerate(v):
        key=r+z;a=key%k
        assert u[a] is None
        u[a]=-z
    validate(u)
    return tuple(u)


@lru_cache(maxsize=200000)
def period_pass(u,g):
    if not isinstance(g,int) or g<=0:raise ValueError("positive gap required")
    v=to_array(u);k=len(u);D=max(map(abs,u),default=0)
    if g>=2*D:return tuple(u),0
    output=[None]*k;fee=0
    for i,key_displacement in enumerate(v):
        A=i+key_displacement
        right=sum(A>i+a*g+v[(i+a*g)%k] for a in range(1,2*D//g+1))
        left=sum(i-a*g+v[(i-a*g)%k]>A for a in range(1,2*D//g+1))
        new=i+g*(right-left)
        assert output[new%k] is None
        output[new%k]=A-new
        fee+=right
    parent=to_inverse(output)
    assert max(map(abs,parent),default=0)<=D
    assert all(g+output[(i+g)%k]-output[i]>0 for i in range(k))
    assert sum(abs((a-b)//g) for a,b in zip(u,parent))<=2*fee
    assert all((a-b)%g==0 for a,b in zip(u,parent))
    return parent,fee


def states(k,D,max_states=100000):
    if k<2 or D<0:raise ValueError("invalid periodic bounds")
    result=[]
    for prefix in product(range(-D,D+1),repeat=k-1):
        last=-sum(prefix)
        if not -D<=last<=D:continue
        u=prefix+(last,)
        if len({(a+v)%k for a,v in enumerate(u)})!=k:continue
        result.append(u)
        if len(result)>max_states:
            return dict(status="UNKNOWN",reason="state cap")
    return dict(status="EXACT",states=result)


def cost(u,word):
    current=tuple(u);total=0;steps=[]
    for index,g in enumerate(word):
        parent,fee=period_pass(current,g)
        steps.append((current,parent,fee,g,index))
        current=parent;total+=fee
    if any(current):raise ValueError("word does not complete periodic input")
    return total,steps


def first_active(u,word):
    v=to_array(u);k=len(u)
    for index,g in enumerate(word):
        parent,fee=period_pass(u,g)
        if not fee:continue
        n=tuple((a-b)//g for a,b in zip(u,parent))
        witness=None
        for i in range(k):
            A=i+v[i];B=i+g+v[(i+g)%k]
            if A>B:
                a=A%k;b=B%k;L=n[b]-n[a]
                z=A-B;C=parent[b]-parent[a]
                assert L>=2 and z==(L-1)*g+C>0
                witness=(a,b,L,z,C)
                break
        assert witness is not None
        assert sum(abs(v) for v in n)<=2*fee
        assert all(period_pass(parent,h)[1]==0 for h in word[:index+1])
        return dict(parent=parent,fee=fee,n=n,g=g,index=index,
                    a=witness[0],b=witness[1],L=witness[2],
                    z=witness[3],C=witness[4])
    assert not any(u)
    return None


def constants(k,D):
    if k<2 or D<1:raise ValueError("positive D and k>=2 required")
    B=(2*D).bit_length()
    P=(2*k+1)**2
    L=k**3*B
    return dict(B=B,P=P,L=L,R=P*(1+L))


def finite_lower(N,k):
    if not 2<=k or N<16*k:
        return dict(status="UNKNOWN",reason="requires N>=16k")
    D=N//16;M=D//k;J=k//2
    family=(2*M+1)**J;c=constants(k,D)
    K=0;capacity=1
    while capacity<family:capacity*=c["R"];K+=1
    repeats=(N-4*D)//k
    return dict(status="LOWER_BOUND",N=N,k=k,D=D,M=M,J=J,family=family,
                cost_lower=K,complete_periods=repeats,value=repeats*K,**c)


def paired_family(k,D,max_states=100000):
    M=D//k;J=k//2
    if (2*M+1)**J>max_states:
        return dict(status="UNKNOWN",reason="family cap")
    out=[]
    for z in product(range(-M,M+1),repeat=J):
        u=[]
        for a in z:u.extend((k*a,-k*a))
        if k%2:u.append(0)
        out.append(tuple(u))
    return dict(status="EXACT",states=out)


def finite_source(u,N):
    v=to_array(u);k=len(u)
    raw=tuple(i+v[i%k] for i in range(N))
    rank={a:r for r,a in enumerate(sorted(raw))}
    x=tuple(rank[a] for a in raw)
    assert sorted(x)==list(range(N))
    assert all(x[i]<x[i+k] for i in range(N-k))
    return raw,x


def witness(N,k,word,max_family_states=100000):
    if any(not isinstance(g,int) or not 0<g<N for g in word) or 1 not in word:
        raise ValueError("legal complete fixed word required")
    bound=finite_lower(N,k)
    if bound["status"]!="LOWER_BOUND":return bound
    family=paired_family(k,bound["D"],max_states=max_family_states)
    if family["status"]!="EXACT":return family
    total=-1;chosen=None
    for u in family["states"]:
        value,_=cost(u,word)
        if value>total:total=value;chosen=u
    assert total>=bound["cost_lower"]
    raw,x=finite_source(chosen,N)
    return dict(status="WITNESS",inverse_displacement=chosen,
                periodic_fee=total,raw=raw,input=x,bound=bound,
                certified_actual_moves_at_least=bound["complete_periods"]*total,
                scope="one actual source lower; not an optimal sorting word")
