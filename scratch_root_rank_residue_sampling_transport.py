"""Rank-interval upset lift of actual divisor sampling and endpoint flux.

The rank kernel is fixed on named key ranks. Coefficients may be combined
only on the same actual history. No image reset or asymptotic claim.
"""
from math import gcd


def validate_kernel(K,N):
    if len(K)!=N or any(len(row)!=N for row in K):
        raise ValueError("rank kernel dimension")
    if any(K[b][a]<0 for b in range(N) for a in range(b+1,N)):
        raise ValueError("nonnegative rank interval weight required")
    for b in range(N):
        for a in range(b+1,N):
            if b and K[b-1][a]<K[b][a]:
                raise ValueError("not an inclusion upset")
            if a+1<N and K[b][a+1]<K[b][a]:
                raise ValueError("not an inclusion upset")


def rectangle_kernel(N,u,v):
    if not 0<=u<v<N:raise ValueError("invalid endpoint rectangle")
    return [[int(b<=u and a>=v) for a in range(N)] for b in range(N)]


def stock(x,d,K):
    return sum(K[x[j]][x[i]] for i in range(len(x))
               for j in range(i+d,len(x),d) if x[i]>x[j])


def sampling(x,q,g,d,K):
    if gcd(q,g)!=d or not all(x[i]<x[i+q] for i in range(len(x)-q)):
        raise ValueError("genuine retained gap and matching atom required")
    Q=q//d;G=g//d;N=len(x)
    J=[0]+[sum(K[x[i+a*g]][x[i]] for i in range(N-a*g)
               if x[i]>x[i+a*g]) for a in range(1,(N-1)//g+1)]
    W=sum(J)
    T=sum(min(G-1,(a*G+Q-1)//Q-1)*J[a] for a in range(1,len(J)))
    R=stock(x,d,K)-W-T
    assert R>=0
    return dict(W=W,T=T,R=R)


def endpoint_functions(K,A,B,c):
    # Each is nonnegative precisely by the rank-interval upset property.
    L=(K[B][c] if c>B else 0)-(K[A][c] if c>A else 0)
    R=(K[c][A] if c<A else 0)-(K[c][B] if c<B else 0)
    assert L>=0 and R>=0
    return L,R


def swap_change(x,i,j,d,K):
    A=x[i];B=x[j]
    if not 0<=i<j<len(x) or A<=B:raise ValueError("actual inverted swap required")
    u=i%d;v=j%d
    delta=-(K[B][A] if u==v else 0)
    outside=middle=0
    for k,c in enumerate(x):
        if k in (i,j):continue
        L,R=endpoint_functions(K,A,B,c)
        if k<i:outside+=((k%d==u)-(k%d==v))*L
        elif k>j:outside+=((k%d==v)-(k%d==u))*R
        else:middle+=(k%d==u)*R+(k%d==v)*L
    delta+=outside-middle
    if u==v:assert outside==0
    return dict(delta=delta,V=middle if u==v else 0,
                external=outside-middle if u!=v else 0,swapWeight=K[B][A])


def pass_trace(x,g,atoms,K):
    a=list(x);Wf=0;W=C=0
    V={d:0 for d in atoms};F={d:0 for d in atoms}
    for i in range(g,len(a)):
        j=i
        while j>=g:
            C+=1
            if a[j-g]<a[j]:break
            Wf+=K[a[j]][a[j-g]]
            for d in atoms:
                z=swap_change(a,j-g,j,d,K)
                if g%d==0:V[d]+=z["V"]
                else:F[d]+=z["external"]
            a[j-g],a[j]=a[j],a[j-g];W+=1;j-=g
    return dict(output=tuple(a),W=W,C=C,Wf=Wf,V=V,F=F)


def whole_word(x,word,atoms,K):
    N=len(x);validate_kernel(K,N)
    if sorted(x)!=list(range(N)):raise ValueError("rank-normalized input required")
    atoms=tuple(sorted(set(atoms)))
    if any(not 0<d<N for d in atoms):raise ValueError("invalid atom")
    initial={d:stock(x,d,K) for d in atoms}
    current=tuple(x);acquired=[];records=[]
    for g in word:
        yes=[False]*N;yes[0]=True
        for h in range(1,N):
            yes[h]=any(h>=b and yes[h-b] for b in acquired)
        chosen={}
        for q in range(1,N):
            d=gcd(q,g)
            if yes[q] and d in atoms and d not in chosen:
                chosen[d]=sampling(current,q,g,d,K)
        before={d:stock(current,d,K) for d in atoms}
        row=pass_trace(current,g,atoms,K);after={d:stock(row["output"],d,K) for d in atoms}
        for d in atoms:
            if g%d==0:assert before[d]-after[d]==row["Wf"]+row["V"][d]
            else:assert after[d]-before[d]==row["F"][d]
            if d in chosen:
                assert row["V"][d]+after[d]==chosen[d]["T"]+chosen[d]["R"]
                assert row["Wf"]==chosen[d]["W"]
        row.update(after=after,chosen=chosen,g=g)
        records.append(row);current=row["output"];acquired.append(g)
    final={d:stock(current,d,K) for d in atoms};ledgers={}
    for d in atoms:
        internal=[r for r in records if r["g"]%d==0]
        picked=[r for r in internal if d in r["chosen"]]
        W=sum(r["Wf"] for r in internal)
        T=sum(r["chosen"][d]["T"] for r in picked)
        R=sum(r["chosen"][d]["R"] for r in picked)
        F=sum(r["F"][d] for r in records if r["g"]%d)
        reserve=sum(r["after"][d] for r in picked)
        otherV=sum(r["V"][d] for r in internal if d not in r["chosen"])
        rhs=initial[d]-final[d]+F+reserve-otherV
        assert W+T+R==rhs
        ledgers[d]=dict(W=W,T=T,R=R,initial=initial[d],final=final[d],
                        flux=F,reserve=reserve,otherV=otherV,rhs=rhs)
    return dict(output=current,records=records,ledgers=ledgers)


def rectangle_stock_capacity(x,d,generators,u,v):
    """Post-checkpoint capacity with actual rank counts, finite holes, no reset."""
    N=len(x)
    if not 0<d<N or not 0<=u<v<N:
        raise ValueError("illegal atom/rank endpoints")
    if any(not 0<g<N for g in generators):
        raise ValueError("illegal retained gap")
    if any(any(x[i]>=x[i+g] for i in range(N-g)) for g in generators):
        raise ValueError("retained orders are not actually held")
    yes=[False]*N;yes[0]=True
    for h in range(1,N):
        yes[h]=any(h>=g and yes[h-g] for g in generators)
    capacity=0;rows=[]
    for r in range(d):
        chain=x[r::d]
        holes=sum(not yes[k*d] for k in range(1,len(chain)))
        low=sum(a<=u for a in chain);high=sum(a>=v for a in chain)
        bound=min(low*high,holes*low,holes*high)
        rows.append(dict(r=r,holes=holes,low=low,high=high,capacity=bound))
        capacity+=bound
    actual=stock(x,d,rectangle_kernel(N,u,v))
    assert actual<=capacity
    return dict(capacity=capacity,actual=actual,rows=rows)
