"""Independent finite inventory/coarea/transport and actual-history audit.

No old kernel, constructor, laboratory, or verifier imported.
"""
from pathlib import Path
from itertools import product, permutations
from functools import lru_cache
from heapq import heappop, heappush
import random
import json


def Gini(F):
    d=len(F)
    return sum((2*r-d+1)*v for r,v in enumerate(sorted(F)))


def boundary(F):
    d=len(F)
    value=d*sum(v*v for v in F)-sum(F)**2-sum((d-1-2*r)*v for r,v in enumerate(F))
    assert value%2==0 and value>=0
    return value//2


def raw(F,N):
    d=len(F);S=sum(F)
    return [i+d*F[i%d]-S for i in range(N)]


def naive_inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def distances(d,constraints):
    output=[]
    for target in range(d):
        D=[None]*d;D[target]=0;heap=[(0,target)]
        while heap:
            value,r=heappop(heap)
            if value!=D[r]:continue
            for s,c in constraints:
                k=(r-s)%d;v=value+c
                if D[k] is None or v<D[k]:
                    D[k]=v;heappush(heap,(v,k))
        assert all(v is not None for v in D)
        output.append(D)
    # matrix[source][target]
    return [[output[b][a] for b in range(d)] for a in range(d)]


def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    assert C>=len(a)-g
    return a,W,C


def inv_merge(x):
    if len(x)<2:return list(x),0
    m=len(x)//2;l,L=inv_merge(x[:m]);r,R=inv_merge(x[m:])
    out=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;total+=len(l)-i
    return out+l[i:]+r[j:],total


def main():
    exact=bounds=cuts=translations=cone_sources=dualities=coareas=0
    for d in range(2,6):
        for F in product(range(-1,3),repeat=d):
            H=max(F)-min(F);G=Gini(F);B=boundary(F)
            assert G==sum(abs(F[r]-F[s]) for r in range(d) for s in range(r+1,d))
            minimum=min(F)
            levels=[{r for r,v in enumerate(F) if v>=minimum+a} for a in range(1,H+1)]
            assert G==sum(len(A)*(d-len(A)) for A in levels)
            assert all(levels[a+1]<=levels[a] for a in range(len(levels)-1))
            cuts+=1
            for q in range(H,H+3):
                N=q*d;x=raw(F,N)
                assert len(set(x))==N
                assert naive_inv(x)==q*G-B
                exact+=1
            for q in [max(0,H-1),H+1]:
                for b in range(d):
                    N=q*d+b;x=raw(F,N);I=naive_inv(x)
                    assert max(0,q-H)*G<=I<=((N+d-1)//d)*G
                    bounds+=1
            assert Gini([v+7 for v in F])==G and boundary([v+7 for v in F])==B
            for s in range(1,d):
                positive=sum(max(0,F[r]-F[(r+s)%d]) for r in range(d))
                crossed=sum(sum(r in A and (r+s)%d not in A for r in range(d)) for A in levels)
                assert positive==crossed
                c=max(F[r]-F[(r+s)%d] for r in range(d))
                assert positive<=d*c
                assert all((r+s)%d in levels[a-c]
                           for a,A in enumerate(levels) if a>=c for r in A)
                coareas+=1

    # Exact small cone optimization versus classical minimum flow dual:
    # enumerate common feasible F and all residue orderings independently.
    for d,constraints in [(3,[(1,1)]),(4,[(1,1)]),(4,[(1,1),(2,1)]),
                          (4,[(1,1),(3,1)]),(5,[(1,1),(2,1)])]:
        D=distances(d,constraints);diam=max(max(row) for row in D)
        feasible=[F for F in product(range(diam+1),repeat=d)
                  if min(F)==0 and all(F[r]-F[(r+s)%d]<=c
                                      for r in range(d) for s,c in constraints)]
        assert feasible
        maxG=max(map(Gini,feasible))
        maxFlow=0
        for sigma in permutations(range(d)):
            w=[0]*d
            for r,v in enumerate(sigma):w[v]=2*r-d+1
            source_units=[v for v in range(d) for _ in range(max(0,w[v]))]
            sink_vertices=[v for v in range(d) if w[v]<0]
            initial=tuple(-w[v] for v in sink_vertices)
            @lru_cache(None)
            def transport(index,remaining):
                if index==len(source_units):
                    assert not any(remaining)
                    return 0
                values=[]
                for a,capacity in enumerate(remaining):
                    if capacity:
                        nxt=list(remaining);nxt[a]-=1
                        values.append(D[source_units[index]][sink_vertices[a]]+
                                      transport(index+1,tuple(nxt)))
                return min(values)
            flow=transport(0,initial)
            primal=max(sum(w[v]*F[v] for v in range(d)) for F in feasible)
            assert flow==primal
            maxFlow=max(maxFlow,flow);dualities+=1
        assert maxG==maxFlow
        for center in range(d):
            F=[D[r][center] for r in range(d)]
            assert all(F[r]-F[(r+s)%d]<=c for r in range(d) for s,c in constraints)
            assert F==[D[(r-center)%d][0] for r in range(d)]
            assert Gini(F)==Gini([row[0] for row in D])
            translations+=1
        cone_sources+=len(feasible)

    # Complete directed unit graph: cut expansion kappa=d, all sources
    # have range<=1, and the coarea bound is a genuine source-class upper.
    for d in range(2,11):
        for bits in product([0,1],repeat=d):
            G=Gini(bits);positive=0
            for s in range(1,d):
                positive+=sum(max(0,bits[r]-bits[(r+s)%d]) for r in range(d))
            assert positive==G and G<=d*(d-1)
            coareas+=1

    rng=random.Random(377061)
    actual_rows=[];Wtotal=Ctotal=passes=inert=held=0
    for d in [32,64,96]:
        E={d,2*d+1,3*d+5,5*d-1}
        constraints=[(g%d,(g-1)//d) for g in E if g%d]
        D=distances(d,constraints);F=[D[r][0] for r in range(d)]
        H=max(F)-min(F);q=4*(H+1);N=q*d
        xraw=raw(F,N);Iexact=q*Gini(F)-boundary(F)
        _,I=inv_merge(xraw);assert I==Iexact
        ranks={v:i for i,v in enumerate(sorted(xraw))};x=[ranks[v] for v in xraw]
        assert all(all(x[i]<x[i+g] for i in range(N-g)) for g in E)
        small={1,2,d//3,d-1};mid=list(E|small);rng.shuffle(mid)
        word=[d-1]+mid+[min(E),2,1]
        cur=x;W=C=0
        for index,g in enumerate(word):
            cur,w,c=insertion(cur,g)
            if index==0:assert w>0
            if g in E:assert w==0;inert+=1
            for z in E:
                assert all(cur[i]<cur[i+z] for i in range(N-z));held+=1
            W+=w;C+=c;passes+=1
        assert cur==list(range(N)) and (2*d-3)*W>=Iexact
        assert C>=W and C>=sum(N-g for g in word)
        Wtotal+=W;Ctotal+=C
        actual_rows.append(dict(N=N,d=d,height=H,gini=Gini(F),boundary=boundary(F),
                                inversions=Iexact,word=word,moves=W,comparisons=C))

    audit=dict(scope='Exact finite non-triangle source inventory, nested cut/coarea '
                     'compatibility and small transport dual checks; no actual all-input upper.',
               leanVerified=False,exactWholePeriodInventoryChecks=exact,
               arbitraryLengthInventoryBounds=bounds,nestedCutChecks=cuts,
               coareaChecks=coareas,feasibleSmallConeSources=cone_sources,
               exactOrderingFlowDualities=dualities,centerTranslationChecks=translations,
               actualWholeHistories=len(actual_rows),actualPasses=passes,
               inertLargePasses=inert,heldLargeOrderChecks=held,
               actualMoves=Wtotal,actualComparisons=Ctotal,rows=actual_rows)
    Path('scratch-root-nontriangle-cone-exact-finite-inventory-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
