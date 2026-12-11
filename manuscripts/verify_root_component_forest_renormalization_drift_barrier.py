"""Independent connected numerical graph and literal macro counterexample.

No old sources/verifiers imported. Component Phi is recomputed from
current ranks/graph; pair and threshold definitions crosscheck small cases.
"""
from pathlib import Path
from fractions import Fraction as F
import json


def abstract(m,M):
    P=m+M+1
    x=[2*m+2*M]+list(range(1,2*m,2))+list(range(2*m+M,2*m+2*M))
    x+=list(range(0,2*m,2))+list(range(2*m,2*m+M))
    E=[(i,P+j) for i in range(1,m+1) for j in range(m)]
    E += [(i,P+j) for i in [0]+list(range(m+1,P)) for j in range(m,m+M)]
    E += [(0,P+j) for j in range(m)]
    assert sorted(x)==list(range(len(x)))
    return P,x,E


def pairphi(x,P):
    return sum((F(1,max(p,j)) for p,a in enumerate(sorted(x[:P],reverse=True),1)
                for j,b in enumerate(sorted(x[P:]),1) if a>b),F(0))


def threshold_phi(x,P,h):
    seq=sorted((a,i<P) for i,a in enumerate(x));ell=0;out=F(0)
    for n in range(1,len(x)):
        ell+=seq[n-1][1]
        out+=h[max(P,n)-ell]-h[abs(P-n)]
    return out


def budget(x,P,E,h,cross=False):
    adjacency=[[] for _ in x]
    for i,j in E:
        if x[i]>x[j]:adjacency[i].append(j);adjacency[j].append(i)
    seen=set();components=[];value=F(0)
    for root in range(len(x)):
        if root in seen or not adjacency[root]:continue
        seen.add(root);todo=[root];part={root}
        while todo:
            u=todo.pop()
            for v in adjacency[u]:
                if v not in seen:seen.add(v);part.add(v);todo.append(v)
        left=[x[v] for v in part if v<P];right=[x[v] for v in part if v>=P]
        f=threshold_phi(left+right,len(left),h)
        if cross:assert f==pairphi(left+right,len(left))
        value+=f;components.append(part)
    return value,len(seen)-len(components),components


def geometry(m,M):
    # Participant ordinal sequence B,A...,R...,U...,V...
    P,x,E=abstract(m,M);n=len(x)
    order=[0]+list(range(1,m+1))+list(range(P,P+m))+list(range(m+1,P))+list(range(P+m,n))
    coord={v:2*n*r*r+r for r,v in enumerate(order)}
    H=max(coord.values())+1
    allpairs=[(i,j) for i in range(P) for j in range(P,n) if coord[i]<=coord[j]]
    expected=set(E)|{(i,P+j) for i in range(1,m+1) for j in range(m,m+M)}
    assert set(allpairs)==expected
    diffs=[coord[j]-coord[i] for i,j in allpairs]
    assert len(set(diffs))==len(diffs) and min(diffs)>0 and max(diffs)<H
    return P,x,E,coord,H


def literal_color(x,H,d):
    y=list(x);fee=0;gap=H+d
    for i in range(gap,2*H):
        key=y[i];j=i
        while j>=gap and y[j-gap]>key:
            y[j]=y[j-gap];j-=gap;fee+=1
        y[j]=key
    return y,fee


def main():
    cases=transitions=losschecks=pairchecks=0;rows=[]
    for m,M in [(2,2),(2,4),(3,3),(3,6),(4,16),(6,36),(8,64)]:
        P,x,E=abstract(m,M);n=len(x);h=[F(0)]
        for k in range(1,n+1):h.append(h[-1]+F(1,k))
        old,r,parts=budget(x,P,E,h,cross=m<=3)
        assert len(parts)==1 and r==n-1
        assert old==threshold_phi(x,P,h)
        if m<=3:assert old==pairphi(x,P);pairchecks+=1
        G=G0=F(0);dropR=0;actualLoss=F(0)
        for i,j in E:
            if x[i]<x[j]:continue
            y=x.copy();y[i],y[j]=y[j],y[i]
            after,nr,newparts=budget(y,P,E,h,cross=m<=3)
            fullafter=threshold_phi(y,P,h)
            recompute_loss=fullafter-after
            if 1<=i<=m:
                assert recompute_loss==0
                jj=j-P
                predicted=int(jj==0)+int(jj==0 and i-1>0)
            elif i>m:
                jj=j-P-m
                assert recompute_loss<=F(m,M+1) if jj==0 else recompute_loss==0
                predicted=int(jj==0)
            elif j>=P+m:
                jj=j-P-m
                assert recompute_loss<=2*m+2+h[M] if jj==0 else recompute_loss==0
                predicted=2 if jj==0 else 1
            else:
                jj=j-P
                assert recompute_loss<=2*m+1+h[M]
                predicted=4 if jj==0 else 2
            assert r-nr==predicted
            G+=1-old+after;G0+=1-old+fullafter;dropR+=r-nr
            actualLoss+=recompute_loss
            transitions+=1;losschecks+=1
        lower=F(m*M*(M-2*m-1),2*(M+m))
        lossbound=m+(m+1)*(2*m+3+h[M])
        assert G0>=lower and actualLoss<=lossbound
        assert G==G0-actualLoss>=lower-lossbound
        assert dropR==2*M+4*m+2
        rows.append(dict(m=m,M=M,sumComponentDeficit=str(G),sumForestDecline=dropR,
                         requiredCoefficient=str(G/dropR),fullPhiDeficit=str(G0),recomputeLoss=str(actualLoss)))
        cases+=1
    # One coefficient1 counterexample is already exact, not a float search.
    assert F(rows[-2]['requiredCoefficient'])>1
    geomchecks=literal=0
    for m,M in [(2,2),(2,4),(3,3)]:
        P,x,E,coord,H=geometry(m,M);geomchecks+=1;n=len(x);shift=H-P
        a=[None]*(2*H)
        for v,value in enumerate(x):a[coord[v]+(H if v>=P else 0)]=shift+value
        lo=iter(range(shift));hi=iter(range(shift+n,2*H))
        for v in range(H):
            if a[v] is None:a[v]=next(lo)
        for v in range(H,2*H):
            if a[v] is None:a[v]=next(hi)
        assert sorted(a)==list(range(2*H))
        participants={coord[v]+(H if v>=P else 0) for v in range(n)}
        for i,j in E:
            if x[i]<x[j]:continue
            d=coord[j]-coord[i];y,fee=literal_color(a,H,d)
            assert fee==1
            expected=x.copy();expected[i],expected[j]=expected[j],expected[i]
            assert [y[coord[v]+(H if v>=P else 0)]-shift for v in range(n)]==expected
            assert all(y[v]==a[v] for v in range(2*H) if v not in participants)
            literal+=1
    divchecks=0
    for C in range(101):
        m=64*(C+1);M=m**3
        lower=F(m*M*(M-2*m-1),2*(M+m))
        # Exact dyadic harmonic bound h_M <= 1+ceil(log2 M).
        upperh=1+(M-1).bit_length()
        lossbound=m+(m+1)*(2*m+3+upperh)
        assert lower-lossbound>C*(2*M+4*m+2)
        divchecks+=1
    audit=dict(scope='All-size drift counterexample to CmpPhi+C forest-rank for every fixed C; coefficient1 on CmpPhi',
               leanVerified=False,exactConnectedGraphStates=cases,
               exactNumericalComponentTransitions=transitions,
               recomputationLossAndForestClassChecks=losschecks,
               initialPairThresholdPhiCrosschecks=pairchecks,
               literalMacroDistinctDifferenceGeometries=geomchecks,
               literalStandardInsertionTransitions=literal,
               explicitGrowingCoefficientBounds=divchecks,rows=rows,
               allSizeLower='Gcmp/sumDeltaRho >= m/4-O(1) when M=m^3',
               boundary='No counterexample claimed for arbitrary larger coefficient on CmpPhi, initial-only bounds or general macro linear mean')
    Path('scratch-root-component-forest-renormalization-drift-barrier-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
