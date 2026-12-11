"""Independent arithmetic, fixed-image, and actual comparison checks.

No imports from frozen algorithms/verifiers. Writes only the NEW audit.
"""
from collections import Counter
from heapq import heappush,heappop
from itertools import combinations,permutations
from math import gcd
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def closure(N,G):
    ok=[False]*N;ok[0]=True
    for i in range(1,N):ok[i]=any(i>=g and ok[i-g] for g in G)
    return ok

def apery(q,G):
    w=[None]*q;w[0]=0;heap=[(0,0)]
    while heap:
        v,r=heappop(heap)
        if w[r]!=v:continue
        for g in G:
            s=(r+g)%q;u=v+g
            if w[s] is None or u<w[s]:w[s]=u;heappush(heap,(u,s))
    return w

def update(w,g):
    q=len(w);m=q//gcd(q,g);out=[]
    for r in range(q):
        values=[k*g+w[(r-k*g)%q] for k in range(m)
                if w[(r-k*g)%q] is not None]
        out.append(min(values) if values else None)
    return out

def insertion(x,word):
    a=list(x);W=C=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C

def basis(N,H,G):
    q=min(G);yes=closure(N,G)
    return [e for e in range(H,H+q) if not yes[e]]

def held(x,G):return all(x[i]<x[i+g] for g in G for i in range(len(x)-g))

def main():
    audit=Counter()
    for q in range(2,13):
        additions=list(range(q+1,2*q+1))
        supports=[(q,)]+[(q,a) for a in additions]
        supports += [(q,a,b) for a,b in combinations(additions,2)]
        for G in supports:
            w=apery(q,G)
            for g in range(q,3*q+1):
                wp=update(w,g)
                assert wp==apery(q,G+(g,))
                audit['minPlusGeneratorUpdates']+=1
                for H in (q,2*q+1,4*q):
                    N=2*H
                    if g>=N:continue  # A priced pass must be legal.
                    old=basis(N,H,G);new=basis(N,H,G+(g,))
                    saving=sum(N-e for e in old)-sum(N-e for e in new)
                    formula=0
                    for e in range(H,H+q):
                        r=e%q
                        if (w[r] is None or e<w[r]) and wp[r] is not None and wp[r]<=e:
                            formula+=N-e
                    assert formula==saving
                    assert set(new)<=set(old)
                    assert ((N-g)+sum(N-e for e in new)-sum(N-e for e in old))==N-g-saving
                    audit['weightedBasisMarginalChecks']+=1

    # All retained entries for bounded legal local alternatives, rather
    # than asserting that scan savings pay actual acquisition costs.
    for N in range(4,9):
        H=N//2
        if N!=2*H:continue
        for q in range(2,H+1):
            for g in range(q+1,N):
                G=(q,);B=basis(N,H,G);Bp=basis(N,H,G+(g,))
                D=sum(N-e for e in B)-sum(N-e for e in Bp)
                for x in permutations(range(N)):
                    if not held(x,G):continue
                    y,w,c=insertion(x,(g,))
                    _,_,C0=insertion(x,tuple(B))
                    _,_,C1=insertion(y,tuple(Bp))
                    assert c+C1-C0==c-D
                    assert c>=N-g and c-(N-g)<=w
                    assert held(y,G+(g,))
                    audit['allRetainedEntryComparisonMarginals']+=1

    # Explicit correction witness: ALL older gaps, not just 2H, are held.
    x=(0,1,2,3,5,6,4);N=7;H=q=2
    assert held(x,tuple(range(2*H,N)))
    B=basis(N,H,(2,3));assert B==[]
    y,w,c=insertion(x,(2,3));assert (w,c)==(1,10)
    P=(N-2)+(N-3)
    assert P==9 and c>P
    assert c==P+(c-P)
    audit['oldTotalUpperCounterexamples']=1

    # Corrected package bounds checked on ALL fitting small entries.
    for N,H,q in ((7,2,2),(8,2,2),(8,4,2),(8,4,4)):
        assert H%q==0
        B=basis(N,H,(q,q+1));b=len(B)
        for x in permutations(range(N)):
            if N>2*H and not held(x,tuple(range(2*H,N))):continue
            y,w,c=insertion(x,(q,q+1))
            z,wb,cb=insertion(y,tuple(B))
            P=(N-q)+(N-q-1)+sum(N-e for e in B)
            E=c-((N-q)+(N-q-1))
            assert E>=0 and E<=w
            if N==2*H:assert c+cb==P+E
            else:assert c+cb<=P+E+(N//2)*b
            audit['correctedActualPackageBounds']+=1

    for d in range(1,65):
        N=20*d;H=10*d;q=4*d
        Vs=[]
        for extra in ((),(6*d,),(7*d,),(6*d,7*d)):
            B=basis(N,H,(q,)+extra)
            Vs.append(sum(N-e for e in B))
        assert Vs[0]-Vs[1]==10*d
        assert Vs[0]-Vs[2]==9*d
        assert Vs[2]-Vs[3]==17*d
        assert Vs[0]-Vs[3]==26*d
        assert (Vs[0]-Vs[1])+(Vs[0]-Vs[2])<Vs[0]-Vs[3]
        audit['scaledNonSubmodularityWitnesses']+=1
        # Saturation correction for consecutive generators.
        for q0 in range(2,20):
            t=d;H0=t*q0;N0=2*H0
            B0=basis(N0,H0,(q0,));B1=basis(N0,H0,(q0,q0+1))
            assert len(B0)-len(B1)==min(t,q0-1)
            audit['consecutiveRemovedCountChecks']+=1

    data=dict(scope='Exact min-plus generator marginal; explicit correction of422 total upper; non-submodular savings',
              leanVerified=False,**dict(audit))
    (ROOT/'scratch-root-apery-marginal-update-and-422-correction-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(data,ensure_ascii=False))

if __name__=='__main__':main()
