"""Independent literal source competition, exact star dual and sorted closure.

Only frozen410 LP is imported as algorithm under test. Numerical matching,
neighbor ranks, dual prices and complete word laws are independent.
"""
from pathlib import Path
from itertools import permutations,combinations
from fractions import Fraction as F
from functools import lru_cache
from random import Random
import json
from scratch_root_exact_dynamic_block_cover import solve_cover


def h(n):return sum((F(1,k) for k in range(1,n+1)),F(0))


def phi(x,U,V):
    L=sorted((x[i] for i in U),reverse=True);R=sorted(x[j] for j in V)
    return sum((F(1,max(p,j)) for p,a in enumerate(L,1)
                for j,b in enumerate(R,1) if a>b),F(0))


def step(x,P,E,col):
    lower={i:sorted(x[j] for u,j in E if u==i and x[i]>x[j]) for i in range(P)}
    degree={i:len(lower[i]) for i in range(P)};baseline=dict(degree)
    y=list(x);fees=[0]*P
    for i,j in col:
        if x[i]>x[j]:
            q=lower[i].index(x[j])+1
            baseline[i]=q-1;fees[i]=1;y[i],y[j]=y[j],y[i]
    newdegree={i:sum(y[i]>y[j] for u,j in E if u==i) for i in range(P)}
    losses=[]
    for i in range(P):
        assert newdegree[i]<=baseline[i]
        losses.append(h(baseline[i])-h(newdegree[i]))
    return tuple(y),sum(fees),sum(losses,F(0)),sum((h(d) for d in degree.values()),F(0)),sum((h(d) for d in newdegree.values()),F(0))


def subsets(values):
    return [tuple(s) for r in range(1,len(values)+1) for s in combinations(values,r)]


def main():
    initialstates=prefixidentities=transitions=histories=0
    for H in range(1,4):
        colors=[[(i,H+i+d) for i in range(H-d)] for d in range(H)]
        E=tuple(e for c in colors for e in c)
        for x in permutations(range(2*H)):
            initialstates+=1
            mean=loss=F(0);n=0
            for word in permutations(range(H)):
                y=x;fee=0;X=F(0);remaining=list(range(H))
                initial=step(y,H,E,[])[3]
                for d in word:
                    current=step(y,H,E,[])[3];total=F(0)
                    for c in remaining:
                        _,f,z,old,new=step(y,H,E,colors[c]);assert old==current
                        total+=f+z+new;transitions+=1
                    assert total==len(remaining)*current;prefixidentities+=1
                    y,f,z,_,_=step(y,H,E,colors[d]);fee+=f;X+=z;remaining.remove(d)
                assert step(y,H,E,[])[3]==0
                mean+=fee;loss+=X;n+=1;histories+=1
            assert (mean+loss)/n==initial
    sortedstates=dualblocks=closurewords=lpchecks=0;halfreports=[]
    for H in range(1,6):
        colors=[[(i,H+i+d) for i in range(H-d)] for d in range(H)]
        E=tuple(e for c in colors for e in c)
        leftsets=list(combinations(range(2*H),H))
        if H>=5:leftsets=leftsets[::28]
        for L in leftsets:
            R=tuple(sorted(set(range(2*H))-set(L)));x=L+R
            d=[sum(x[i]>x[j] for u,j in E if u==i) for i in range(H)]
            price=sum((h(k) for k in d),F(0));dual=sum((F(1,j-H-i+1) for i,j in E if x[i]>x[j]),F(0))
            assert price==dual;sortedstates+=1
            for U in subsets(list(range(H))):
                for V in subsets(list(range(H,2*H))):
                    if any(x[i]>x[j] and (i,j) not in E for i in U for j in V):continue
                    dp=sum((F(1,j-H-i+1) for i in U for j in V if x[i]>x[j]),F(0))
                    assert dp<=phi(x,U,V);dualblocks+=1
            if H<=4 or L==leftsets[0]:
                cert=solve_cover(x,H,E);assert cert['status']=='exact' and cert['value']==price;lpchecks+=1
            if H>4:continue
            for word in permutations(range(H)):
                y=x;fee=0;loss=F(0)
                for d0 in word:
                    y,f,z,_,_=step(y,H,E,colors[d0]);fee+=f;loss+=z
                    assert list(y[:H])==sorted(y[:H]) and list(y[H:])==sorted(y[H:])
                closurewords+=1
                # Wordwise equality is NOT asserted: harmonic drift is mean.
        rotation=tuple(list(range(H,2*H))+list(range(H)))
        if H<=4:
            total=loss=F(0);count=0
            for word in permutations(range(H)):
                y=rotation;cost=0;X=F(0)
                for d0 in word:y,f,z,_,_=step(y,H,E,colors[d0]);cost+=f;X+=z
                total+=cost;loss+=X;count+=1
            f=[]
            for r in range(H):f.append(1+sum((f[2*d-r-1] for d in range(r+1) if 2*d-r-1>=0),F(0))/(r+1))
            expected=sum(f,F(0));price=(H+1)*h(H)-H
            assert total/count==expected and loss/count==price-expected
            halfreports.append(dict(H=H,staticOptimum=str(price),actualMean=str(expected),externalLossMean=str(loss/count)))
    rng=Random(411);generic=0
    for P,Q in [(3,4),(5,5),(8,6)]:
        for _ in range(40):
            x=list(range(P+Q));rng.shuffle(x)
            E=[(i,P+j) for i in range(P) for j in range(Q) if rng.random()<.6]
            colors=[[(i,j) for i,j in E if (i+j-P)%max(P,Q)==d] for d in range(max(P,Q))]
            old=step(x,P,E,[])[3];total=F(0)
            for c in colors:
                _,f,z,_,new=step(x,P,E,c);total+=f+z+new
            assert total==len(colors)*old;generic+=1
    audit=dict(scope='Exact competing-source harmonic dissipation for all fixed-role proper-colored graphs; sorted-half static-cover optimum',
               leanVerified=False,completeSmallMacroInputStates=initialstates,
               completeSmallColorWordHistories=histories,
               exactConditionalSourceCompetitionChecks=prefixidentities,
               conditionalNumericColorTransitions=transitions,
               sortedHalfInputStates=sortedstates,admissibleSortedBlockDualInequalities=dualblocks,
               completeSortedHalfClosureWords=closurewords,independentExactLPOptimumCrosschecks=lpchecks,
               boundedGenericProperGraphStates=generic,halfRotationReports=halfreports,
               allSizeIdentity='E W=sum_i h_initialdegree_i-E cumulative actual other-source depletion',
               sortedCoverOptimum='R(x)=sum_i h_degree_i at every sorted-half prefix; left stars have no other dissipation',
               unresolved='General linear cumulative competition lower, actual cross-band transfer and full main/secondary objectives')
    Path('scratch-root-source-competition-exact-harmonic-dissipation-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
