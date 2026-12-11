"""Exact finite audit of the paid expander/joint-inversion discount lemma.

Spectral hypotheses are certified by rational LDL, never FFT estimates.
Literal histories audit the fee transfers; no finite ratio extrapolation.
"""
from fractions import Fraction as F
from heapq import heappop, heappush
from pathlib import Path
import json
import random
from verify_root_oct28_weighted_ray_compiler import run_pass


def spectral(m, B):
    # m*sum_(a,r)(z[r+a]-z[r])^2 - d*(m*sum z^2-(sum z)^2).
    d=len(B)
    A=[[d for j in range(m)] for i in range(m)]
    for i in range(m):
        A[i][i]-=d*m
    for a in B:
        for r in range(m):
            s=(r+a)%m
            A[r][r]+=m;A[s][s]+=m
            A[r][s]-=m;A[s][r]-=m
    assert all(sum(row)==0 for row in A)
    # On the complement of constants, use coordinates with z[-1]=0.
    M=[[F(A[i][j]) for j in range(m-1)] for i in range(m-1)]
    for k in range(m-1):
        pivot=M[k][k]
        if pivot<=0:
            return False
        for i in range(k+1,m-1):
            for j in range(i,m-1):
                M[i][j]-=M[i][k]*M[j][k]/pivot
                M[j][i]=M[i][j]
    return True


def apery(m,P):
    dist=[10**30]*m;dist[0]=0;q=[(0,0)]
    while q:
        v,r=heappop(q)
        if v!=dist[r]:continue
        for g in P:
            s=(r+g)%m
            if v+g<dist[s]:
                dist[s]=v+g;heappush(q,(v+g,s))
    return dist


def audit(m,B):
    assert spectral(m,B)
    P=sorted({m}|{m+a for a in B}|{2*m-a for a in B},reverse=True)
    p=len(P);d=len(B)
    t=0
    while 2*m*3**t>=4**t:t+=1
    w=apery(m,P);c=max(w)-m+1
    assert c<=2*m*t
    N=4*m*t
    holes=[h for h in range(1,c) if h<w[h%m]]
    G=len(holes)
    R=0
    while 2*(2*d+1)**(R+1)<=m:R+=1
    assert 2*G>=m*R
    Q=sum(N-h for h in holes)
    assert 2*Q>=N*G
    rng=random.Random(8123+m)
    cases=[list(range(N)),list(reversed(range(N)))]
    for _ in range(4):
        a=list(range(N));rng.shuffle(a);cases.append(a)
    # An actual common fixed source, rank-normalized once at the start.
    raw=[(i//m-w[i%m]//m,i) for i in range(N)]
    order=sorted(range(N),key=lambda i:raw[i]);a=[0]*N
    for rank,i in enumerate(order):a[i]=rank
    cases.append(a)
    records=[]
    for original in cases:
        a=original;W=C=Bscan=0
        for g in P:
            a,wg,cg,bg,_=run_pass(a,g)
            assert 2*m*wg<=N*N
            W+=wg;C+=cg;Bscan+=bg
        prefix=(W,C,Bscan)
        assert all(a[i]<a[i+g] for g in P for i in range(N-g))
        foot=sum(abs(i-v) for i,v in enumerate(a))
        assert foot<3*N*m
        a,wg,cg,bg,_=run_pass(a,1)
        assert wg<=4*foot and wg<=Q
        W+=wg;C+=cg;Bscan+=bg
        assert a==list(range(N))
        assert W+C+Bscan<=p*(F(N*N,m)+2*N)+24*N*m+2*N
        assert Bscan==sum(N-g for g in P)+N-1
        records.append(dict(prefix=list(prefix),suffix=[wg,cg,bg],
                            footrule=foot,total=W+C+Bscan))
    return dict(m=m,B=B,N=N,conductor=c,genus=G,R=R,t=t,
                Q_suffix=Q,histories=records)


if __name__=='__main__':
    rows=[]
    for m in [3,5,7,11,17,23,31]:
        B=list(range(1,(m+1)//2))
        # Thin the test seed deterministically, preserving exact certificate.
        for a in list(reversed(B)):
            candidate=[b for b in B if b!=a]
            if candidate and spectral(m,candidate):B=candidate
        rows.append(audit(m,B))
    output=dict(status='PASS',scope='finite rational hypotheses and literal transfer',rows=rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',spectral_certificates=len(rows),
                          literal_histories=sum(len(r['histories']) for r in rows),
                          maximum_N=max(r['N'] for r in rows))))
