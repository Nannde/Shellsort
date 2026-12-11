"""Follow ONE full-prefix Apéry original through actual rotated later rows.

Exact periodic complete insertion endpoints with carried original IDs.
Not an asymptotic global bound, and not independent per-row maxima.
"""
import heapq
import json


def apery(B,H,c=1,rho=7,R=2):
    lam=rho-B
    inv=pow(c,-1,B)
    generators=[]
    for a in range(1,B.bit_length()+4):
        oldH=R**a*H
        oldc=c*pow(lam,a,oldH)%oldH
        generators.append(oldH+oldc)
    A=[10**200]*B
    A[0]=0
    pq=[(0,0)]
    while pq:
        distance,r=heapq.heappop(pq)
        if distance!=A[r]:
            continue
        for g in generators:
            rr=(r+inv*g)%B
            new=distance+g
            if new<A[rr]:
                A[rr]=new
                heapq.heappush(pq,(new,rr))
    assert max(A)<2**(B.bit_length()+4)*H
    return [A[-inv*i%B] for i in range(B)]


def pass_(V,J,g):
    B=len(V)
    right=[0]*B
    left=[0]*B
    for ell in range(1,(max(V)-min(V))//g+2):
        shift=ell*g
        for i in range(B):
            j=(i+shift)%B
            if (V[i],J[i])>(shift+V[j],shift+J[j]):
                right[i]+=1
                left[j]+=1
    outV=[None]*B
    outJ=[None]*B
    for i in range(B):
        delta=g*(right[i]-left[i])
        destination=(i+delta)%B
        assert outV[destination] is None
        outV[destination]=V[i]-delta
        outJ[destination]=J[i]-delta
    assert sum(outV)==sum(V)
    assert sum(outJ)==sum(J)
    # Actual acquired order, including carried original IDs.
    assert all((outV[i],outJ[i])<=(g+outV[(i+g)%B],
                                   g+outJ[(i+g)%B]) for i in range(B))
    return outV,outJ,sum(right)


def history(t,hstart):
    B=1<<t
    H=1<<hstart
    lam=7-B
    c=1
    V=apery(B,H,c)
    J=[0]*B
    records=[]
    total=0
    while H>=B:
        before=list(V)
        V,J,wanchor=pass_(V,J,H)
        assert wanchor==0
        gaps=[]
        d=1
        while d<H:
            gaps.append(H+c*d%H)
            d*=B
        moves=0
        for g in reversed(gaps):
            V,J,w=pass_(V,J,g)
            moves+=w
        total+=moves
        records.append(dict(H=H,c=c,passes=len(gaps),
                            moves_per_key=moves/B,
                            cumulative_moves_per_key=total/B,
                            input_range_over_H=(max(before)-min(before))/H,
                            output_range_over_H=(max(V)-min(V))/H))
        H//=2
        if H:
            c=c*pow(lam,-1,H)%H
    return dict(t=t,B=B,hstart=hstart,rows=records,
                total_moves_per_key=total/B)


def literal_crosscheck():
    B,H,c,N=16,1024,1,1<<18
    lam=7-B
    V=apery(B,H,c)
    J=[0]*B
    raw=[i+V[i%B] for i in range(N)]
    order=sorted(range(N),key=lambda i:(raw[i],i))
    ranks=[0]*N
    for rank,i in enumerate(order):
        ranks[i]=rank
    data=list(range(N))
    moves=comparisons=scans=0
    def actual_pass(g):
        nonlocal moves,comparisons,scans
        for i in range(g,N):
            scans+=1
            key=data[i]
            pos=i
            while pos>=g:
                comparisons+=1
                if ranks[data[pos-g]]<=ranks[key]:
                    break
                data[pos]=data[pos-g]
                pos-=g
                moves+=1
            data[pos]=key
    # Every real prefix request, from a genuinely vacuous starting row.
    old_rows=[]
    depth=1
    while (H<<depth)<=N:
        oldH=H<<depth
        oldc=pow(lam,depth,oldH)
        old_rows.append((oldH,oldc))
        depth+=1
    prefix_passes=0
    for oldH,oldc in reversed(old_rows):
        actual_pass(oldH)
        prefix_passes+=1
        ds=[]
        d=1
        while d<oldH:
            ds.append(d)
            d*=B
        for d in reversed(ds):
            actual_pass(oldH+oldc*d%oldH)
            prefix_passes+=1
    assert moves==0
    endpoint_checks=0
    rows=[]
    for _ in range(3):
        actual_pass(H)
        V,J,w=pass_(V,J,H)
        assert w==0
        ds=[]
        d=1
        while d<H:
            ds.append(d)
            d*=B
        for d in reversed(ds):
            g=H+c*d%H
            actual_pass(g)
            V,J,w=pass_(V,J,g)
            for i in range(N//4,3*N//4):
                assert raw[data[i]]-i==V[i%B]
                assert data[i]-i==J[i%B]
                endpoint_checks+=1
        rows.append({'H':H,'c':c})
        H//=2
        c=c*pow(lam,-1,H)%H
    return dict(N=N,B=B,rows=rows,prefix_passes=prefix_passes,
                successful_shifts=moves,comparisons=comparisons,scans=scans,
                raw_and_original_id_endpoint_checks=endpoint_checks)


if __name__=='__main__':
    cases=[history(t,4*t) for t in range(3,11)]
    literal=literal_crosscheck()
    output={'cases':cases,'literal':literal,'failures':0}
    with open('scratch-agent-oct28-global-apery-full-history-probe-audit.json','w') as f:
        json.dump(output,f,indent=2)
    for case in cases:
        print(json.dumps({'B':case['B'],'hstart':case['hstart'],
                          'total_moves_per_key':case['total_moves_per_key'],
                          'row_moves':[r['moves_per_key'] for r in case['rows']]}))
    print(json.dumps({'literal':literal}))
