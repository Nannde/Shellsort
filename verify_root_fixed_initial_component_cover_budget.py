"""Independent fixed-entry partition, shared-color numeric and debt audit.

No old source or verifier imported. Phi defined directly by local sorted
numeric keys; every prefix retains the SAME initial component vertex sets.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
from functools import lru_cache
import json


def parts(x,P,edges):
    adjacency=[[] for _ in x]
    for i,j in edges:
        if x[i]>x[j]:adjacency[i].append(j);adjacency[j].append(i)
    seen=set();out=[]
    for root in range(len(x)):
        if root in seen or not adjacency[root]:continue
        seen.add(root);todo=[root];group={root}
        while todo:
            u=todo.pop()
            for v in adjacency[u]:
                if v not in seen:seen.add(v);group.add(v);todo.append(v)
        out.append(group)
    return out


@lru_cache(None)
def pair_phi(left,right):
    return sum((F(1,max(p,j)) for p,a in enumerate(left,1)
                for j,b in enumerate(right,1) if a>b),F(0))


def phi(x,P,C):
    left=tuple(sorted((x[v] for v in C if v<P),reverse=True))
    right=tuple(sorted(x[v] for v in C if v>=P))
    return pair_phi(left,right)


def U(x,P,Cs):return sum((phi(x,P,C) for C in Cs),F(0))


def localcover(x,P,E,Cs):
    return all(x[i]<x[j] or (i,j) in E for C in Cs
               for i in C if i<P for j in C if j>=P)


def single(x,i,j):
    y=list(x);assert y[i]>y[j];y[i],y[j]=y[j],y[i];return tuple(y)


def gatepass(x,P,color,Cs):
    y=list(x);fee=0;sumrebate=F(0)
    for i,j in color:
        if x[i]>x[j]:y[i],y[j]=y[j],y[i];fee+=1
    for C in Cs:
        singles=sum((phi(x,P,C)-phi(single(x,i,j),P,C)
                    for i,j in color if i in C and j in C and x[i]>x[j]),F(0))
        rebate=phi(x,P,C)-phi(y,P,C)-singles
        assert rebate>=0;sumrebate+=rebate
    return tuple(y),fee,sumrebate


def defect(x,P,E,Cs,colors):
    export=F(0)
    for C in Cs:
        for i in C:
            if i>=P:continue
            for j in C:
                if j<P or x[i]<x[j] or (i,j) in E:continue
                export+=phi(x,P,C)-phi(single(x,i,j),P,C)-1
    batch=sum((gatepass(x,P,col,Cs)[2] for col in colors),F(0))
    return export-batch


def main():
    inputs=coverinputs=strictinputs=histories=martingales=defectchecks=telescopes=0
    for H in range(1,5):
        colors=[[(i,H+i+d) for i in range(H-d)] for d in range(H)]
        E={e for col in colors for e in col}
        for x in permutations(range(2*H)):
            Cs=parts(x,H,E);cover=localcover(x,H,E,Cs)
            globalcover=localcover(x,H,E,[set(range(2*H))])
            inputs+=1;coverinputs+=cover;strictinputs+=cover and not globalcover
            u0=U(x,H,Cs);assert u0<sum(map(len,Cs)) if Cs else u0==0
            # All states: independently direct local-defect sum.
            G=sum((fee-u0+U(y,H,Cs) for col in colors
                   for y,fee,_ in [gatepass(x,H,col,Cs)]),F(0))
            assert G==defect(x,H,E,Cs,colors);defectchecks+=1
            # Complete histories for EVERY locally covered H4 input, and
            # all arbitrary inputs H<=3 to check the general signed law.
            if H>=4 and not cover:continue
            total=rebates=terminal=debt=F(0);words=0
            for word in permutations(range(H)):
                y=tuple(x);fee=0;B=F(0);remaining=list(range(H))
                for d in word:
                    old=U(y,H,Cs)
                    g=sum((f-old+U(z,H,Cs) for c in remaining
                           for z,f,_ in [gatepass(y,H,colors[c],Cs)]),F(0))
                    assert g==defect(y,H,E,Cs,[colors[c] for c in remaining])
                    debt+=g/len(remaining)
                    if cover:
                        actualrebates=sum((gatepass(y,H,colors[c],Cs)[2] for c in remaining),F(0))
                        assert g+actualrebates==0;martingales+=1
                    z,f,b=gatepass(y,H,colors[d],Cs)
                    # Keys never leave fixed entry components, including
                    # after current graph splits or vertices become isolated.
                    for C in Cs:assert sorted(z[v] for v in C)==sorted(x[v] for v in C)
                    y=z;fee+=f;B+=b;remaining.remove(d)
                total+=fee;rebates+=B;terminal+=U(y,H,Cs);words+=1;histories+=1
                if cover:assert U(y,H,Cs)==0
            assert total==words*u0-terminal+debt;telescopes+=1
            if cover:assert total+rebates==words*u0
    H=3;x=(1,2,4,5,0,3)
    colors=[[(i,H+i+d) for i in range(H-d)] for d in range(H)];E={e for c in colors for e in c}
    Cs=parts(x,H,E)
    assert localcover(x,H,E,Cs) and not localcover(x,H,E,[set(range(6))])
    assert U(x,H,Cs)==F(5,2) and phi(x,H,set(range(6)))==F(7,3)
    cost=0
    for word in permutations(range(H)):
        y=x
        for d in word:y,f,b=gatepass(y,H,colors[d],Cs);cost+=f;assert b==0
    assert F(cost,6)==F(5,2)
    # Stop at one genuinely exposed prefix, then recompute a remainder
    # certificate ONCE; do not add many fresh partition prices.
    stopping=0
    H=3
    for x in permutations(range(6)):
        for first in range(H):
            init=parts(x,H,E);y,_,_=gatepass(x,H,colors[first],init)
            current=parts(y,H,E)
            if not localcover(y,H,E,current):continue
            mean=F(0)
            for suffix in permutations([d for d in range(H) if d!=first]):
                z=y;fees=0
                for d in suffix:z,f,_=gatepass(z,H,colors[d],current);fees+=f
                mean+=F(fees,2)
            assert mean<=U(y,H,current);stopping+=1
    audit=dict(scope='Fixed initial component local-cover linear budget and exact localized signed debt for arbitrary inputs',
               leanVerified=False,completeMacroInputStates=inputs,
               locallyInversionCoveredInputs=coverinputs,
               locallyCoveredButGlobalCoverFalse=strictinputs,
               currentStateInternalDefectIdentities=defectchecks,
               completeSharedColorWordHistories=histories,
               coveredPrefixMartingaleIdentities=martingales,
               fullInputLocalizedDebtTelescopes=telescopes,
               exposedStoppingRemainderCertificates=stopping,
               strictExample=dict(input=[1,2,4,5,0,3],localPhi='5/2',globalPhi='7/3',exactWordMean='5/2'),
               allSizeResult='E_COLOR W+E fixed-local actual rebates=sum entryPhi < entry active endpoints under local cover',
               unresolved='Missing inversions INTERNAL to an entry component and full main/secondary goals')
    Path('scratch-root-fixed-initial-component-cover-budget-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
