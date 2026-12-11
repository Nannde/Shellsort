"""Actual true-prefix certificates for the conditional 118-distance lemma."""
import heapq
import json
from random import Random


def construct(B,m,j,c):
    H=B**m;D=B**j;Q=H//D;lam=7-B
    coins={}
    def add(residue,g):
        residue%=Q
        if residue and g<coins.get(residue,10**200):
            coins[residue]=g
    # Every possible high-coordinate carry of each TRUE older gap.
    depth=H.bit_length()+3
    for a in range(1,depth+1):
        oldH=(1<<a)*H
        oldc=c*pow(lam,a,oldH)%oldH
        d=1
        while d<H:
            g=oldH+oldc*d%oldH
            shift=pow(lam,a,H)*d%H
            quotient,remainder=divmod(shift,D)
            add(quotient,g)
            if remainder:
                add(quotient+1,g)
            d*=B
    # The actual higher current targets are already acquired.
    for k in range(j+1,m):
        d=B**k
        add(d//D,H+c*d%H)
    A=[10**200]*Q;A[0]=0;pq=[(0,0)]
    while pq:
        price,r=heapq.heappop(pq)
        if price!=A[r]:
            continue
        for residue,g in coins.items():
            rr=(r+residue)%Q
            if price+g<A[rr]:
                A[rr]=price+g
                heapq.heappush(pq,(price+g,rr))
    assert max(A)<(1<<(depth+1))*H
    phi=[A[-z%Q] for z in range(Q)]
    g=H+c*D%H
    oldH=2*H;oldc=c*lam%oldH
    G=oldH+oldc*D%oldH
    far=H+c*(B*D)%H
    P=G+far
    coefficient=(7*g-P)//H
    assert 7*g-P==coefficient*H and coefficient>=2
    lower=oldH+oldc*(D//B)%oldH
    assert lower<4*H
    for z in range(Q):
        assert phi[z]-phi[(z+7)%Q]<=P
        assert phi[z]-phi[(z-1)%Q]<=lower
    left=[0]*Q;right=[0]*Q;maxell=0;edgechecks=0
    for ell in range(1,(max(phi)-min(phi))//g+2):
        for z in range(Q):
            edgechecks+=1
            if phi[z]>ell*g+phi[(z+ell)%Q]:
                assert ell%7 and ell<=118
                maxell=max(maxell,ell)
                right[z]+=1
                left[(z+ell)%Q]+=1
    out=[None]*Q;ids=[None]*Q
    for z in range(Q):
        delta=right[z]-left[z]
        dest=(z+delta)%Q
        assert out[dest] is None
        out[dest]=phi[z]-g*delta
        ids[dest]=-g*delta
    assert sum(out)==sum(phi) and sum(ids)==0
    assert all((out[z],ids[z])<=(g+out[(z+1)%Q],g+ids[(z+1)%Q]) for z in range(Q))
    return dict(B=B,m=m,j=j,c=c,H=H,D=D,Q=Q,g=g,phi=phi,
                out=out,ids=ids,old_depth=depth,edgechecks=edgechecks,
                W=sum(right),max_inverted_runner_distance=maxell,
                true_parent_H_coefficient=coefficient)


def literal(case):
    B,m,j,c,H,D,Q=(case[k] for k in ('B','m','j','c','H','D','Q'))
    phi=case['phi'];inv=pow(c,-1,H);N=1<<18
    raw=[i+phi[(inv*i%H)//D] for i in range(N)]
    order=sorted(range(N),key=lambda i:(raw[i],i))
    rank=[0]*N
    for r,i in enumerate(order):
        rank[i]=r
    data=list(range(N))
    W=C=S=passes=0
    def run(g):
        nonlocal W,C,S,passes
        passes+=1
        for i in range(g,N):
            S+=1;key=data[i];dest=i
            while dest>=g:
                C+=1
                if rank[data[dest-g]]<rank[key]:
                    break
                data[dest]=data[dest-g];dest-=g;W+=1
            data[dest]=key
    top=H.bit_length()-1
    while 1<<top<N:
        top+=1
    for exponent in range(top,H.bit_length()-2,-1):
        K=1<<exponent;depth=exponent-(H.bit_length()-1)
        unit=c*pow(7-B,depth,K)%K
        run(K)
        ds=[];d=1
        while d<K:
            ds.append(d);d*=B
        for d in reversed(ds):
            if K==H and d<=D:
                continue
            run(K+unit*d%K)
    assert W==0
    prefixpasses=passes
    run(case['g'])
    endpoints=0
    for i in range(N//4,3*N//4):
        z=(inv*i%H)//D
        assert raw[data[i]]-i==case['out'][z]
        assert data[i]-i==case['ids'][z]
        endpoints+=1
    return dict(N=N,prefix_and_higher_passes=prefixpasses,
                actual_target_moves=W,comparisons=C,scans=S,
                raw_and_original_id_endpoint_checks=endpoints)


if __name__=='__main__':
    rng=Random(281028118)
    cases=[]
    for B,m,j in [(8,3,1),(16,3,1),(16,3,2),(32,3,1)]:
        H=B**m
        for c in [1,H-1,2*rng.randrange(H//2)+1]:
            cases.append(construct(B,m,j,c))
    finite=literal(cases[2])
    saved=[]
    for case in cases:
        saved.append({k:v for k,v in case.items() if k not in ('phi','out','ids')})
        saved[-1]['moves_per_key']=case['W']/case['Q']
    output={'cases':saved,'literal':finite,'failures':0}
    with open('scratch-agent-oct28-global-conditional-bulk-certificate-audit.json','w') as f:
        json.dump(output,f,indent=2)
    print(json.dumps(output,indent=2))
