"""Independent actual graph, component Phi and legal macro drift barrier.

No frozen sources/verifiers imported. Direct ranked-pair Phi and exact
threshold Phi crosscheck all bounded numerical states.
"""
from pathlib import Path
from fractions import Fraction as F
import json


def state(m,M):
    T=M+m+2
    x=[2*T-2,2*T-1]+[M+3+2*i for i in range(m)]+[M+2*m+2+t for t in range(M)]
    x+=[2+s for s in range(M)]+[M+2+2*j for j in range(m)]+[0,1]
    E=[(i,T+j) for i in [0,1] for j in range(T)]
    E += [(i,T+j) for i in range(2,2+m) for j in range(M,T)]
    E += [(i,T+j) for i in range(2+m,T) for j in [T-2,T-1]]
    assert sorted(x)==list(range(2*T))
    return T,x,E


def harmonic(n):return sum((F(1,k) for k in range(1,n+1)),F(0))


def pairphi(x,P):
    return sum((F(1,max(p,j)) for p,a in enumerate(sorted(x[:P],reverse=True),1)
                for j,b in enumerate(sorted(x[P:]),1) if a>b),F(0))


def thresholdphi(x,P):
    left=set(x[:P]);ell=0;out=F(0)
    for n in range(1,len(x)):
        ell+=n-1 in left
        c=max(P,n)-ell
        out+=harmonic(c)-harmonic(abs(P-n))
    return out


def components(x,P,E):
    adj=[[] for _ in x]
    for i,j in E:
        if x[i]>x[j]:adj[i].append(j);adj[j].append(i)
    seen=set();Cs=[]
    for root in range(len(x)):
        if root in seen or not adj[root]:continue
        seen.add(root);todo=[root];C={root}
        while todo:
            u=todo.pop()
            for v in adj[u]:
                if v not in seen:seen.add(v);C.add(v);todo.append(v)
        Cs.append(C)
    value=F(0)
    for C in Cs:
        left=[x[v] for v in C if v<P];right=[x[v] for v in C if v>=P]
        value+=pairphi(left+right,len(left))
    return value,len(seen)-len(Cs),len(seen),Cs


def macro_embedding(m,M):
    T,x,E=state(m,M);n=len(x)
    order=[0,1]+list(range(T,T+M))+list(range(2,2+m))
    order+=list(range(T+M,2*T-2))+list(range(2+m,T))+[2*T-2,2*T-1]
    coords={v:2*n*r*r+r for r,v in enumerate(order)};H=max(coords.values())+1
    available={(i,j) for i in range(T) for j in range(T,2*T) if coords[i]<=coords[j]}
    assert available==set(E)
    ds=[coords[j]-coords[i] for i,j in E]
    assert len(ds)==len(set(ds)) and 0<min(ds)<=max(ds)<H
    a=[None]*(2*H);shift=H-T
    for v,key in enumerate(x):a[coords[v]+(H if v>=T else 0)]=key+shift
    lo=iter(range(shift));hi=iter(range(H+T,2*H))
    for i in range(H):
        if a[i] is None:a[i]=next(lo)
    for i in range(H,2*H):
        if a[i] is None:a[i]=next(hi)
    assert sorted(a)==list(range(2*H))
    return T,x,E,coords,H,a


def insertion(x,g):
    a=list(x);fee=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g and a[j-g]>key:a[j]=a[j-g];j-=g;fee+=1
        a[j]=key
    return a,fee


def main():
    cases=transitions=pairchecks=0;rows=[]
    for m,M in [(2,2),(3,3),(4,8),(4,16),(6,18),(9,27)]:
        T,x,E=state(m,M);old,r,A,Cs=components(x,T,E)
        assert len(Cs)==1 and A==2*T and r==2*T-1
        assert old==pairphi(x,T)==thresholdphi(x,T);pairchecks+=1
        count=0;drop=F(0);retirement=0
        for i,j in E:
            if x[i]<x[j]:continue
            y=x.copy();y[i],y[j]=y[j],y[i]
            new,rp,Ap,parts=components(y,T,E)
            assert len(parts)==1 and new==pairphi(y,T)
            assert new==thresholdphi(y,T)
            predicted=int(j==2*T-2)+int(i==1)
            assert A-Ap==r-rp==predicted
            if 2<=i<2+m and T+M<=j<2*T-2:
                ii=i-2;jj=j-(T+M)
                assert old-new<=F(2*(ii-jj)+1,M+2)
            else:assert old-new<=4
            drop+=old-new;retirement+=r-rp;count+=1;transitions+=1
        E_m=m*(m+1)//2;K=4*M+4*m+4
        S=F(m*(m+1)*(2*m+1),6*(M+2))
        assert count==E_m+K and retirement==2*T
        assert drop<=S+4*K
        harmonic_bound=2*harmonic(T)+sum((harmonic(i+3) for i in range(m)),F(0))+M*F(3,2)
        rows.append(dict(m=m,M=M,activeVertices=2*T,activeInverseColors=count,
                         summedComponentPhiDrop=str(drop),summedForestDecline=retirement,
                         harmonicActualMeanUpper=str(harmonic_bound)))
        cases+=1
    embeddings=literal=0
    for m,M in [(2,2),(3,3)]:
        T,x,E,coords,H,a=macro_embedding(m,M)
        locations={coords[v]+(H if v>=T else 0) for v in range(2*T)}
        for i,j in E:
            if x[i]<x[j]:continue
            y,c=insertion(a,H+coords[j]-coords[i]);assert c==1
            expected=x.copy();expected[i],expected[j]=expected[j],expected[i]
            assert [y[coords[v]+(H if v>=T else 0)]-(H-T) for v in range(2*T)]==expected
            assert all(a[v]==y[v] for v in range(2*H) if v not in locations)
            literal+=1
        embeddings+=1
    # Larger SAME initial graph sums via exact threshold crossing counts;
    # no claim that all post-component graphs were independently replayed
    # at these sizes. The connectivity proof supplies their equality.
    aggregate_reports=[]
    for s in [4,8,12,20,32]:
        m=s*s;M=s*s*s;T=M+m+2;N=2*T
        left=set([N-2,N-1]+[M+3+2*i for i in range(m)]+list(range(M+2*m+2,N-2)))
        weights=[0]*N
        weights[N-2]=weights[N-1]=T
        for i in range(m):weights[M+3+2*i]=i+3
        for r in range(M+2*m+2,N-2):weights[r]=2
        weights[0]=weights[1]=-T
        for r in range(2,M+2):weights[r]=-2
        for j in range(m):weights[M+2+2*j]=-(m-j+2)
        assert sum(weights)==0
        prefix=ell=0;totaldrop=F(0)
        for n in range(1,N):
            prefix+=weights[n-1];ell+=n-1 in left
            assert prefix<=0
            c=max(T,n)-ell;assert c>=M+2
            totaldrop+=F(-prefix,c)
        colors=m*(m+1)//2+4*M+4*m+4
        aggregate_reports.append(dict(s=s,m=m,M=M,activeVertices=2*T,
            activeInverseColors=colors,exactAggregatePhiDrop=str(totaldrop),
            coefficientOneForestDeficit=str(F(colors)-totaldrop-2*T),
            coefficientTwoForestDeficit=str(F(colors)-2*totaldrop-2*T),
            scope='Exact initial threshold sum; post-component equality uses the proved two-anchor invariant'))
    assert F(aggregate_reports[2]['coefficientOneForestDeficit'])>0
    assert F(aggregate_reports[-1]['coefficientTwoForestDeficit'])>0
    coeffchecks=0
    for aa in [0,F(1,2),1,2,10,100]:
        for C in [0,F(1,2),1,10,100]:
            s=int(66*aa+8*C)+2;m=s*s;M=s*s*s;T=M+m+2
            S=F(m*(m+1)*(2*m+1),6*(M+2));K=4*M+4*m+4
            assert S<=s**3 and K<=8*s**3 and T<=2*s**3
            assert F(m*(m+1),2)-aa*(S+4*K)-2*C*T>0
            coeffchecks+=1
    audit=dict(scope='All-size drift exclusion of every fixed a CmpPhi+C forest/endpoint stock; true mean remains linear',
               leanVerified=False,connectedNumericParameterStates=cases,
               exactSingleColorComponentTransitions=transitions,
               initialPairThresholdCrosschecks=pairchecks,
               literalMacroUniqueDifferenceEmbeddings=embeddings,
               literalStandardInsertionTransitions=literal,
               explicitFixedCoefficientDivergenceChoices=coeffchecks,rows=rows,
               exactLargerInitialAggregateStates=len(aggregate_reports),
               largerAggregateReports=aggregate_reports,
               allSizeDeficitLower='1/2 s^4-(33a+4C)s^3>0 if s>66a+8C',
               actualMeanUpper='2h_T+sum_i h_(i+3)+3M/2=O(T) for m=s^2,M=s^3',
               boundary='No nonlinear or deferred potential excluded, no superlinear actual cost or final main/secondary bound')
    Path('scratch-root-double-anchor-component-drift-scaling-barrier-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    compact={k:v for k,v in audit.items() if k not in ['rows','largerAggregateReports']}
    compact['largerSigns']=[dict(s=r['s'],activeVertices=r['activeVertices'],
                                coefficientOneDeficitPositive=F(r['coefficientOneForestDeficit'])>0,
                                coefficientTwoDeficitPositive=F(r['coefficientTwoForestDeficit'])>0)
                           for r in aggregate_reports]
    print(json.dumps(compact,ensure_ascii=False))


if __name__=='__main__':main()
