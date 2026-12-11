"""All-height binary move lower from first-fold ancestry.

No mutating import. This certifies moves independently of pass count/scans.
The full unrestricted matching problem is not solved.
"""
from collections import defaultdict,Counter


def normal_word(N,word):
    if N<2 or any(not isinstance(g,int) or not 0<g<N for g in word):
        raise ValueError("legal positive gaps required")
    result=[];record=N+1
    for g in word:
        if g%2 and g<record:
            result.append(g);record=g
            if g==1:break
    if not result or result[-1]!=1:
        raise ValueError("a complete fixed binary merger must include gap one")
    return tuple(result)


def step(e,q):
    r=(q-1)//2;d=(e+r)//q
    return ((-1 if d%2 else 1)*(e-q*d),abs(d))


def profile(M,word):
    ans=[]
    for e in range(M+1):
        s=e;c=0
        for q in word:
            s,w=step(s,q);c+=w
        if s:raise ValueError("word does not complete the tested edge")
        ans.append(c)
    return ans


def branch_bound(M):
    if M<1:raise ValueError("positive radius required")
    # B=1+floor(log2(4M)); D=1+2B, all exact integers.
    B=(4*M).bit_length()
    return B,1+2*B


def area_lower(M):
    B,D=branch_bound(M);n=M+1;power=1;lower=0;K=0
    while power<n:
        lower+=n-power;power*=D;K+=1
    return dict(M=M,B=B,D=D,value=lower,positive_tail_terms=K)


def ancestry(M,word):
    if not word or word[-1]!=1 or any(q%2==0 for q in word) or any(a<=b for a,b in zip(word,word[1:])):
        raise ValueError("strictly descending odd normal word ending one required")
    A=profile(M,word);groups=defaultdict(list);parents={}
    for e in range(1,M+1):
        index=next(i for i,q in enumerate(word) if q<=2*e-1)
        q=word[index];p=word[index-1] if index else 2*M+1
        # Cropping initially inert gaps is permitted before this routine.
        assert p>=2*e+1
        d=(e+(q-1)//2)//q;u=e-d*q;t=abs(u)
        eps=-1 if u<0 else 1
        assert 0<=t<e and q>=2*t+1
        assert A[e]==d+A[t]
        assert all(step(t,g)==(t,0) for g in word[:index+1])
        groups[(t,d,eps)].append((q,p,e))
        parents[e]=(t,d,eps,q)
    B,D=branch_bound(M)
    for (t,d,eps),values in groups.items():
        values.sort(reverse=True)
        for (q0,p0,e0),(q,p,e) in zip(values,values[1:]):
            assert q0>=p>=2*d*q+2*eps*t+1
            z0=(2*d-1)*q0+2*eps*t
            z=(2*d-1)*q+2*eps*t
            assert z>0 and z0>=2*d*z+(2*d-1)
        assert len(values)<=B
    c=Counter(A);prefix=0
    for k in range(max(A)+1):
        prefix+=c[k]
        assert prefix<=D**k
        if k:assert c[k]<=2*B*sum(c[j] for j in range(k))
    assert sum(A)>=area_lower(M)["value"]
    return dict(profile=A,parents=parents,groups=dict(groups),B=B,D=D,
                lower=area_lower(M)["value"])


def common_source(N):
    m=N//2
    return tuple(m+i//2 if i%2==0 else i//2 for i in range(N))


def lifted_source(N,d):
    if not 0<d<N or N%d:raise ValueError("require exact physical residue lift")
    n=N//d;base=common_source(n)
    # disjoint ordered rank ranges for different d-residue classes
    return tuple((i%d)*n+base[i//d] for i in range(N))


def even_barrier_source(arities):
    if not arities:return (0,)
    k=arities[0]
    if k<2 or k%2:raise ValueError("even arities required")
    child=even_barrier_source(arities[1:])
    n=len(child);N=k*n;target=common_source(N);x=[0]*N
    for r in range(k):
        values=target[r::k]
        assert list(values)==sorted(values)
        for i,rank in enumerate(child):x[r+k*i]=values[rank]
    return tuple(x)


def even_barrier_lower(arities):
    if not arities:return 0
    k=arities[0]
    if k<2 or k%2:raise ValueError("even arities required")
    N=1
    for r in arities:N*=r
    return k*even_barrier_lower(arities[1:])+area_lower(N//2)["value"]
