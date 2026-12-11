"""Independent exact positive witnesses and retained-image checks for PC."""
from itertools import product
from heapq import heappop,heappush
from math import isqrt
from random import Random
from pathlib import Path
from collections import Counter
import json


def table(H,B,c):
    ds=[]; bs=[]; gs=[]; d=1
    while d<H:
        ds.append(d); bs.append(min(B,H//d)); gs.append(H+(c*d)%H); d*=B
    return ds,bs,gs


def positive_repr(n,H,B,c):
    ds,bs,gs=table(H,B,c); remain=n; aa=[]
    for d,b,g in zip(ds,bs,gs):
        assert remain%d==0
        a=((remain//d)*pow(g//d,-1,b))%b
        aa.append(a); remain-=a*g
    assert remain%H==0
    assert n==sum(a*g for a,g in zip(aa,gs))+(remain//H)*H
    assert all(0<=a<b for a,b in zip(aa,bs))
    return aa,remain//H


def apery(H,gaps):
    dist=[None]*H; dist[0]=0; heap=[(0,0)]
    while heap:
        cost,res=heappop(heap)
        if cost!=dist[res]: continue
        for g in gaps:
            nr=(res+g)%H; nc=cost+g
            if dist[nr] is None or nc<dist[nr]: dist[nr]=nc; heappush(heap,(nc,nr))
    assert all(x is not None for x in dist)
    return dist


def main():
    rng=Random(281030); totals=Counter(); cases=[]
    for H in [2,4,8,16,32,64,128,256,512]:
        for B in [2,4,8,16]:
            for c in rng.sample(list(range(1,H,2)),min(6,H//2)):
                ds,bs,gs=table(H,B,c); A=sum((b-1)*g for b,g in zip(bs,gs))
                assert A<2*H*sum(b-1 for b in bs)
                residues={sum(a*g for a,g in zip(aa,gs))%H for aa in product(*(range(b) for b in bs))}
                assert len(residues)==H
                totals['canonical_residues']+=H
                oracle=apery(H,gs)
                assert max(oracle)<=A
                totals['independent_apery_tables']+=1
                for n in range(max(0,A-H+1),max(0,A-H+1)+3*H):
                    aa,k=positive_repr(n,H,B,c); assert k>=0
                    assert n>=oracle[n%H]
                    totals['cofinite_positive_witnesses']+=1
                for _ in range(16):
                    K=2*H*len(ds)*(B-1)+rng.randrange(0,4*H)
                    # Any older generator of size at least C is covered, regardless of its unit.
                    oldH=1<<(K-1).bit_length(); oldc=rng.randrange(1,oldH,2)
                    oldgs=table(oldH,B,oldc)[2]
                    for n in [oldH]+oldgs:
                        aa,k=positive_repr(n,H,B,c); assert k>=0
                        totals['older_arbitrary_unit_witnesses']+=1
    for B in [2,4,8,16]:
        Hs=[512>>j for j in range(7)]; cs=[rng.randrange(1,H,2) for H in Hs]
        allgaps=[]
        for at,(H,c) in enumerate(zip(Hs,cs)):
            allgaps += [H]+table(H,B,c)[2]
            m=len(table(H,B,c)[0]); C=2*H*m*(B-1)
            retained=[i for i in range(at+1) if Hs[i]<C]
            recent=[]
            for i in retained: recent += [Hs[i]]+table(Hs[i],B,cs[i])[2]
            assert apery(H,allgaps)==apery(H,recent)
            totals['whole_history_image_equalities']+=1
            cases.append(dict(B=B,H=H,tables=at+1,retained=len(retained),threshold=C))
    max_k=0
    for t in range(1,65):
        B=1<<t; minm=isqrt(B**5)
        if minm*minm<B**5: minm+=1
        for m in [minm,minm+1,2*minm,4*minm,16*B**4//max(1,t),B**5]:
            q=isqrt(m)//(8*B)
            if q<2: continue
            R=1<<(q.bit_length()-1)
            assert m>=B**2*isqrt(B) # production lower condition, exact PC5 checked below.
            assert m<256*B*B*R*R
            assert B<(16*R)**4
            assert 2*m*B<2**57*R**14<=R**71
            value=1; k=0
            while value<2*m*(B-1): value*=R; k+=1
            assert k<=71; max_k=max(max_k,k)
            totals['symbolic_production_parameters']+=1
    result=dict(scope='PC canonical positive mixed-radix witnesses, independent shortest-path Apéry/image equalities, and exact symbolic production count bounds.',totals=dict(totals),max_sampled_k=max_k,history_examples=cases)
    Path('scratch-agent-oct28-lower-rotating-prefix-compression-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),max_sampled_k=max_k)))


if __name__=='__main__': main()
