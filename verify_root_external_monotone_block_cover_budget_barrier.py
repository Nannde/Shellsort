"""Independent true external numeric updates and fractional-cover dual audit.

No old kernels/verifiers imported. Direct sorted-pair Phi, complete global
color words, literal exchanges and exact coordinate inequalities.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations,combinations
from functools import lru_cache
import json


@lru_cache(None)
def pairphi(L,R):
    return sum((F(1,max(p,j)) for p,a in enumerate(L,1)
                for j,b in enumerate(R,1) if a>b),F(0))


def phi(x,U,V):
    return pairphi(tuple(sorted((x[i] for i in U),reverse=True)),
                   tuple(sorted(x[j] for j in V)))


def step(x,color,U,V):
    before=phi(x,U,V);internal=[];external=[]
    for i,j in color:
        (internal if i in U and j in V else external).append((i,j))
    y=list(x);fee=0;singles=F(0)
    for i,j in internal:
        if x[i]>x[j]:
            z=list(x);z[i],z[j]=z[j],z[i]
            singles+=before-phi(z,U,V)
            y[i],y[j]=y[j],y[i];fee+=1
    middle=phi(y,U,V);rebate=before-middle-singles;assert rebate>=0
    for i,j in external:
        if y[i]>y[j]:y[i],y[j]=y[j],y[i]
    after=phi(y,U,V);externaldrop=middle-after;assert externaldrop>=0
    # Independent real full matching at once has identical numeric state.
    z=list(x)
    for i,j in color:
        if x[i]>x[j]:z[i],z[j]=z[j],z[i]
    assert y==z
    return tuple(y),fee,rebate,externaldrop


def nonempty_subsets(values):
    return [set(C) for n in range(1,len(values)+1) for C in combinations(values,n)]


def main():
    blockstates=words=prefixchecks=externalchecks=0
    for P,Q in [(2,2),(2,3),(3,2)]:
        colors=[[(i,P+j) for i in range(P) for j in range(Q) if (i+j)%max(P,Q)==d]
                for d in range(max(P,Q))]
        blocks=[(U,V) for U in nonempty_subsets(list(range(P)))
                for V in nonempty_subsets(list(range(P,P+Q)))]
        for x in permutations(range(P+Q)):
            for U,V in blocks:
                initial=phi(x,U,V);total=B=X=F(0);count=0
                for word in permutations(range(len(colors))):
                    y=tuple(x);fee=0;rebates=loss=F(0);remaining=list(range(len(colors)))
                    for d in word:
                        old=phi(y,U,V);drift=F(0)
                        for c in remaining:
                            z,f,b,e=step(y,colors[c],U,V)
                            drift+=f+phi(z,U,V)+b+e-old
                        assert drift==0;prefixchecks+=1
                        y,f,b,e=step(y,colors[d],U,V)
                        fee+=f;rebates+=b;loss+=e;remaining.remove(d)
                        externalchecks+=e>0
                    assert phi(y,U,V)==0
                    total+=fee;B+=rebates;X+=loss;count+=1;words+=1
                assert (total+B+X)/count==initial;blockstates+=1
    # Sparse true macro graphs: ONLY initially locally covered blocks,
    # including blocks not immutable inversion components.
    sparseblocks=sparsewords=0
    H=3;colors=[[(i,H+i+d) for i in range(H-d)] for d in range(H)]
    E={e for c in colors for e in c}
    blocks=[(U,V) for U in nonempty_subsets(list(range(H)))
            for V in nonempty_subsets(list(range(H,2*H)))]
    for x in permutations(range(6)):
        for U,V in blocks:
            if not all(x[i]<x[j] or (i,j) in E for i in U for j in V):continue
            total=B=X=F(0)
            for word in permutations(range(H)):
                y=x;fee=0;rebates=loss=F(0)
                for d in word:
                    y,f,b,e=step(y,colors[d],U,V);fee+=f;rebates+=b;loss+=e
                assert phi(y,U,V)==0
                total+=fee;B+=rebates;X+=loss;sparsewords+=1
            assert (total+B+X)/6==phi(x,U,V);sparseblocks+=1
    rectchecks=edgechecks=0
    for H in range(1,8):
        y=tuple(list(range(H,2*H))+list(range(H)))
        for U in nonempty_subsets(list(range(H))):
            for js in nonempty_subsets(list(range(H))):
                if max(U)>min(js):continue
                V={H+j for j in js}
                charge=sum((F(1,j-i+1) for i in U for j in js),F(0))
                price=phi(y,U,V);assert charge<=price
                for i in U:
                    for j in js:
                        p=sum(u>=i for u in U);q=sum(v<=j for v in js)
                        assert j-i+1>=p+q-1>=max(p,q);edgechecks+=1
                rectchecks+=1
    summations=0
    for H in range(1,201):
        h=sum((F(1,k) for k in range(1,H+1)),F(0))
        edgeprice=sum((F(H-d,d+1) for d in range(H)),F(0))
        starprice=sum((sum((F(1,k) for k in range(1,r+1)),F(0)) for r in range(1,H+1)),F(0))
        assert edgeprice==starprice==(H+1)*h-H;summations+=1
    audit=dict(scope='Robust local inversion-cover Phi with real external monotone updates; exact static fractional-cover harmonic ceiling',
               leanVerified=False,completeGraphInputBlockStates=blockstates,
               completeGlobalColorWordBlockHistories=words,
               exposedGlobalConditionalMartingaleChecks=prefixchecks,
               positiveExternalUpdateChecks=externalchecks,
               initiallyCoveredSparseMacroBlocks=sparseblocks,
               completeSparseColorBlockHistories=sparsewords,
               allSmallAdmissibleRectangles=rectchecks,
               rectangleEdgeDualInequalities=edgechecks,
               exactHalfRotationDualStarSummations=summations,
               robustIdentity='E W_internal+E actual internal rebate+E external Phi drop=Phi_initial',
               exactStaticCoverOptimum='(H+1)h_H-H=Theta(H log H), even with nonnegative fractional overlaps',
               actualHalfRotationCost='198 gives E_WORD W<2H; no general linear upper proved here',
               unresolved='Paid dynamic rank-position decomposition and full main/secondary bounds')
    Path('scratch-root-external-monotone-block-cover-budget-barrier-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
