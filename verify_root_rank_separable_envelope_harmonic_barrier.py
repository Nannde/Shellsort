"""Independent translated/reflected ordinary histories and quantifier audit.

Only392's frozen DP is imported as an algorithm under test. Numerical
reference is standard insertion on distinct keys, no old verifier import.
"""
from pathlib import Path
from fractions import Fraction as F
from random import Random
from itertools import permutations
import json
from scratch_root_coupled_greedy_matching_rank_credit import expected_rank_credit


def input_state(m,H,k):
    assert 0<=k<=H-1-m*m
    x = [None]*(2*H)
    for i in range(m):
        x[k+i] = H+k+i
        x[H+k+m*(i+1)] = H-m+k+i
    lo = 0
    for i in range(H):
        if x[i] is None:
            x[i] = lo
            lo += 1
    for i in range(k):
        x[H+i] = H-m+i
    high = H+k+m
    for i in range(H,2*H):
        if x[i] is None:
            x[i] = high
            high += 1
    assert sorted(x)==list(range(2*H))
    return x,H+k


def run(x,a,H,word):
    y=list(x);alpha=beta=moves=0;route=[y.index(a)]
    for d in word:
        h=H+d
        for i in range(h,len(y)):
            key=y[i];j=i
            while j>=h and y[j-h]>key:
                value=y[j-h]
                alpha+=value==a;beta+=key==a;moves+=1
                if value==a:route.append(j)
                if key==a:route.append(j-h)
                y[j]=value;j-=h
            y[j]=key
    return alpha,beta,moves,route


def main():
    rng=Random(394)
    h=[F(0)]
    for i in range(1,81):h.append(h[-1]+F(1,i))
    numeric=geometry=dpchecks=rankcoverage=0
    for m in range(1,7):
        for extra in [0,3]:
            H=2*m*m+1+extra
            K=H-1-m*m
            covered=set()
            shifts=range(K+1) if m<=3 else sorted({0,1,K//2,K-1,K})
            for k in shifts:
                x,a=input_state(m,H,k)
                activeleft=set(range(k,k+m))
                activeright={H+k+m*(j+1) for j in range(m)}
                active=activeleft|activeright
                colors={}
                for i in range(H):
                    for j in range(i,H):
                        u,v=i,H+j
                        if u in active and v in active:
                            colors[j-i]=colors.get(j-i,0)+1
                        elif u not in active and v not in active:
                            assert x[u]<x[v]
                        elif u not in active:
                            assert x[u]<H-m+k
                        else:
                            assert x[v]>H+k+m-1
                assert colors=={c:1 for c in range(1,m*m+1)}
                geometry+=1
                ref=[2*H-1-v for v in x[::-1]]
                ra=2*H-1-a
                covered.update([a,ra])
                if m<=4:
                    for xx,rank,target in [(x,a,(1+h[m])/2),(ref,ra,(h[m]-1)/2)]:
                        mask=sum(1<<i for i,v in enumerate(xx) if v<rank)
                        r=expected_rank_credit(H,mask,xx.index(rank),timeout_seconds=15)
                        assert r['status']=='exact' and F(r['expectedLargerRankCredit'])==target
                        dpchecks+=1
                base,ba=input_state(m,m*m+1,0)
                for _ in range(12):
                    word=list(range(H));rng.shuffle(word)
                    restricted=[d for d in word if 1<=d<=m*m]
                    aa,bb,w,route=run(x,a,H,word)
                    a0,b0,w0,r0=run(base,ba,m*m+1,restricted)
                    embed=lambda pos:k+pos if pos<m*m+1 else H+k+pos-(m*m+1)
                    assert (aa,bb,w,route)==(a0,b0,w0,list(map(embed,r0)))
                    ar,br,wr,rr=run(ref,ra,H,word)
                    assert (ar,br,wr,rr)==(bb,aa,w,[2*H-1-v for v in route])
                    numeric+=2
            if m<=3:
                assert covered==set(range(m*m,2*H-m*m))
                rankcoverage+=len(covered)
                # Exact sum of the separately constructed lower bounds.
                assert sum((h[m]-1)/2 if a<H else (h[m]+1)/2 for a in covered)==(H-m*m)*h[m]
    # Exhaustive same-word equality on ALL colors for small H; for larger
    # all-H claims use the proved order-preserving induced active graph.
    exhaustive=0
    for H,k in [(2,0),(3,0),(3,1),(4,2)]:
        x,a=input_state(1,H,k)
        for word in permutations(range(H)):
            aa,bb,w,_=run(x,a,H,word)
            assert (aa,bb,w)==(1,0,1)
            exhaustive+=1
    parameterchecks=0
    for H in range(3,1001):
        m=0
        while 2*(m+1)*(m+1)<=H-1:m+=1
        assert m>=1 and 2*m*m<=H-1
        count=2*(H-m*m)
        assert count>=H+1
        assert (H-m*m)*h[m]>0
        parameterchecks+=1
    audit=dict(scope='All-size rank-separable envelope barrier; NOT same-input total lower',
               leanVerified=False,ordinaryTranslatedGeometryCases=geometry,
               sameWordNumericTranslatedAndReflectedHistories=numeric,
               exactTranslatedReflectedDPChecks=dpchecks,
               exhaustivelyCoveredRankInstances=rankcoverage,
               completeSmallColorWords=exhaustive,
               allHIntegerParameterChecks=parameterchecks,
               separateEnvelopeLower='sum_a sup_x E alpha_a >= (H-m^2) h_m = Omega(H log H)',
               eachConstructedInputWholeCost='E W = 2m-h_m',
               forbiddenInference='No sup_x sum_a Omega(H log H) follows; general linear macroband mean remains OPEN')
    Path('scratch-root-rank-separable-envelope-harmonic-barrier-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
