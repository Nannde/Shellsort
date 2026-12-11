"""DR1--5: exact parent-respecting arbitrary-q grid compiler.

No claim of short growing codes; all bounds require a checked input code.
"""
from fractions import Fraction as F
from scratch_root_oct26_staircase_compiler import Staircase
from scratch_root_oct26_circular_code_certificate import check


def ceil_fraction(x):
    return -((-x.numerator)//x.denominator)


def rounded_code(code,q):
    check(code)
    assert q>=2
    xs=list(map(F,code['points']))
    alphas=list(map(F,code['costs']))
    C=F(code['C'])
    errors=[]
    ys=[]
    betas=[]
    A=F(0)
    for i,(x,alpha) in enumerate(zip(xs,alphas)):
        b=max(sum((errors[j] for j in P),F(0))/k
              for k,P in zip((2,3),code['parents'][i]))
        Y=F(ceil_fraction(q*(x+b)),q)
        e=Y-x
        A+=1/alpha
        assert 0<=e<=alpha*A/q
        errors.append(e)
        ys.append(Y%1)
        betas.append(alpha+e)
    E=max(sum((errors[j] for j in U),F(0)) for U in code['cover'])
    assert E<=C*A/q
    z=[]
    for pair in code['parents']:
        z.append(1+max(sum((z[j] for j in P),F(0))/k for k,P in zip((2,3),pair)))
    Z=max(sum((z[j] for j in U),F(0)) for U in code['cover'])
    assert all(e<=zz/q for e,zz in zip(errors,z))
    return dict(points=list(map(str,ys)),costs=list(map(str,betas)),
                parents=code['parents'],cover=code['cover'],C=str(C+E),
                errors=list(map(str,errors)),cover_shift=str(E),
                original_C=str(C),original_A=str(A),q=q,
                dag_errors=list(map(str,z)),dag_cover_error=str(Z))


def check_rounded(code):
    """Independent rational subset/arc checks; accepts zero points and C>=1."""
    xs=list(map(F,code['points']))
    alphas=list(map(F,code['costs']))
    C=F(code['C'])
    assert len(xs)==len(alphas)==len(code['parents'])
    assert C>0 and all(0<=x<1 for x in xs) and all(a>0 for a in alphas)

    def sums(U,limit):
        assert len(set(U))==len(U) and all(0<=j<limit for j in U)
        return sum((xs[j] for j in U),F(0)),sum((alphas[j] for j in U),F(0))

    for i,(x,a) in enumerate(zip(xs,alphas)):
        for k,U in zip((2,3),code['parents'][i]):
            s,p=sums(U,i)
            assert p+(k*x-s)%1<=k*a
    intervals=[]
    full=False
    for U in code['cover']:
        s,p=sums(U,len(xs))
        assert p<=C
        s%=1
        length=C-p
        if length>=1:
            full=True
        elif s+length<=1:
            intervals.append((s,s+length))
        else:
            intervals.extend(((s,F(1)),(F(0),s+length-1)))
    if not full:
        right=F(0)
        for left,end in sorted(intervals):
            assert left<=right,('uncovered',right,left)
            right=max(right,end)
        assert right==1
    return True


def compile_code(code,q):
    rounded=rounded_code(code,q)
    check_rounded(rounded)
    state=Staircase(q)
    word=[]
    history=[]
    for point in rounded['points']:
        r=int(q*F(point))
        if r:
            h=min(state.value(2*r)//2,state.value(3*r)//3)
            g=r+q*(r-h)
            if g<state.apery(r):
                state=state.acquire(g)
                word.append(g)
        history.append(state.stats()[0])
    A=F(rounded['original_A'])
    C=F(rounded['original_C'])
    rounded_A=sum((1/F(b) for b in rounded['costs']),F(0))
    coarse=q*(q+1)*C*(1+A/q)*(1+A/(q+1))-q+1
    sharp=q*(q+1+rounded_A)*F(rounded['C'])-q+1
    assert state.stats()[0]<=sharp<=coarse
    Z=F(rounded['dag_cover_error'])
    direct=q*(q+1)*C+(2*q+1)*Z-q+1
    assert state.stats()[0]<=direct
    return dict(q=q,word=word,passes=len(word),conductor=state.stats()[0],
                coarse_bound=str(coarse),bound=str(min(sharp,direct)),
                reciprocal_price_bound=str(sharp),direct_dag_bound=str(direct),history=history,
                rounded=rounded)
